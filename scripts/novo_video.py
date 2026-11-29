"""Cria a pasta de um novo vídeo a partir dos templates.

Uso:
    ./run.sh new_video "Título do vídeo"
    ./run.sh new_video "Título" --artigo _2026/axiomas
    ./run.sh new_video --artigo _2026/axiomas          (usa o título do artigo)
    ./run.sh new_video "Título" --nome nome_curto      (escolhe o nome da pasta)

Cria _<ano atual>/<nome_curto>/ com video.md e cortes.md dos templates,
cenas.py só com os imports e assets/.gitkeep, e roda as checagens nela. Com --artigo, lê o frontmatter
do artigo (por ../articles ou pelo GitHub) para preencher titulo e serie, e
usa o mesmo nome curto do artigo.

Só usa a biblioteca padrão.
"""

import argparse
import re
import subprocess
import sys
import unicodedata
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ARTICLES_LOCAL = RAIZ.parent / 'articles'
ARTICLES_GITHUB = (
    'https://raw.githubusercontent.com/joaovitorwitt/articles/main/{}/artigo.md'
)

# Palavras que não entram no nome curto.
PALAVRAS_VAZIAS = {
    'o', 'a', 'os', 'as', 'um', 'uma', 'uns', 'umas',
    'de', 'da', 'do', 'das', 'dos', 'e', 'em', 'no', 'na', 'nos', 'nas',
    'por', 'pelo', 'pela', 'para', 'pra', 'com', 'ao', 'aos', 'que',
}  # fmt: skip

CENAS_PY = 'from manim import *\n\nfrom estilo import *\n'


def nome_curto(titulo):
    """'Por que a soma é comutativa?' -> 'por_que_soma_comutativa'."""
    sem_acento = (
        unicodedata.normalize('NFKD', titulo).encode('ascii', 'ignore').decode()
    )
    palavras = re.findall(r'[a-z0-9]+', sem_acento.lower())
    uteis = [p for p in palavras if p not in PALAVRAS_VAZIAS] or palavras
    return '_'.join(uteis)


def ler_frontmatter(texto):
    linhas = texto.splitlines()
    campos = {}
    if not linhas or linhas[0].strip() != '---':
        return campos
    for linha in linhas[1:]:
        if linha.strip() == '---':
            break
        m = re.match(r'^([A-Za-z_]\w*)\s*:\s*(.*)$', linha)
        if m:
            valor = m.group(2).strip()
            if len(valor) >= 2 and valor[0] == valor[-1] and valor[0] in '"\'':
                valor = valor[1:-1]
            campos[m.group(1)] = valor
    return campos


def ler_artigo(caminho):
    """Devolve (frontmatter, origem). Tenta ../articles e depois o GitHub."""
    local = ARTICLES_LOCAL / caminho / 'artigo.md'
    if local.is_file():
        return ler_frontmatter(local.read_text(encoding='utf-8')), str(local)
    url = ARTICLES_GITHUB.format(caminho)
    try:
        with urllib.request.urlopen(url, timeout=15) as resposta:
            return ler_frontmatter(resposta.read().decode('utf-8')), url
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None, url
        raise


def aspas(valor):
    return '"' + valor.replace('"', '\\"') + '"'


def preencher(template, campos):
    """Troca os valores do frontmatter do template pelos de `campos`."""
    linhas = template.splitlines(keepends=True)
    for i, linha in enumerate(linhas):
        m = re.match(r'^([A-Za-z_]\w*)\s*:', linha)
        if m and m.group(1) in campos:
            linhas[i] = f'{m.group(1)}: {campos[m.group(1)]}\n'
        if i > 0 and linha.strip() == '---':
            break
    return ''.join(linhas)


def main():
    for fluxo in (sys.stdout, sys.stderr):
        if hasattr(fluxo, 'reconfigure'):
            fluxo.reconfigure(encoding='utf-8')
    parser = argparse.ArgumentParser(
        prog='./run.sh new_video', description='Cria a pasta de um novo vídeo.'
    )
    parser.add_argument('titulo', nargs='?', default='', help='título do vídeo')
    parser.add_argument(
        '--artigo',
        default='',
        help='caminho do artigo no repositório articles (ex.: _2026/axiomas)',
    )
    parser.add_argument('--nome', default='', help='nome curto da pasta, em snake_case')
    args = parser.parse_args()

    titulo = args.titulo.strip()
    artigo = args.artigo.strip().strip('/')
    serie = ''

    if artigo:
        campos, origem = ler_artigo(artigo)
        if campos is None:
            print(f'Artigo não encontrado: {origem}')
            return 1
        print(f'Artigo lido de {origem}')
        serie = campos.get('serie', '')
        if campos.get('titulo'):
            if titulo and titulo != campos['titulo']:
                print(
                    f'Aviso: usando o título do artigo ("{campos["titulo"]}") em vez de "{titulo}"'
                )
            titulo = campos['titulo']
        elif titulo:
            print('Aviso: o artigo ainda não tem título; usando o título passado.')

    if not titulo and not artigo:
        parser.error('informe o título ou --artigo')

    nome = args.nome or (artigo.rsplit('/', 1)[-1] if artigo else nome_curto(titulo))
    if not re.fullmatch(r'[a-z0-9]+(_[a-z0-9]+)*', nome):
        print(f'Nome curto inválido: "{nome}" (use snake_case, sem acentos)')
        return 1

    pasta = RAIZ / f'_{date.today().year}' / nome
    if pasta.exists():
        print(f'Já existe: {pasta.relative_to(RAIZ).as_posix()}')
        return 1

    templates = RAIZ / '_templates'
    video = preencher(
        (templates / 'video.md').read_text(encoding='utf-8'),
        {
            'titulo': aspas(titulo),
            'artigo': aspas(artigo),
            'serie': serie,
            'status': 'ideia',
        },
    )

    (pasta / 'assets').mkdir(parents=True)
    (pasta / 'assets' / '.gitkeep').touch()
    (pasta / 'video.md').write_text(video, encoding='utf-8')
    (pasta / 'cortes.md').write_text(
        (templates / 'cortes.md').read_text(encoding='utf-8'), encoding='utf-8'
    )
    (pasta / 'cenas.py').write_text(CENAS_PY, encoding='utf-8')

    rel = pasta.relative_to(RAIZ).as_posix()
    print(f'Criado {rel}/')
    for arquivo in ('video.md', 'cenas.py', 'cortes.md', 'assets/.gitkeep'):
        print(f'  {rel}/{arquivo}')
    print(flush=True)
    checagens = subprocess.run(
        [sys.executable, str(RAIZ / 'scripts' / 'checagens.py'), str(pasta)]
    )
    return checagens.returncode


if __name__ == '__main__':
    sys.exit(main())

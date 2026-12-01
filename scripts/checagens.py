"""Checagens automáticas (sem IA) da pasta de um vídeo.

Uso:
    python scripts/checagens.py _2026/axiomas
    ./run.sh check _2026/axiomas

Verifica:
- frontmatter do video.md com todos os campos e status válido;
- a lista de cenas vem dos blocos "## Cena: X" do video.md ou, se ele não tiver
  nenhum, do plano.md (vídeo que segue o artigo);
- cada cena tem uma classe X em cenas.py, e vice-versa;
- as cenas citadas em cortes.md existem na lista de cenas;
- os arquivos de assets/ referenciados em cenas.py existem;
- lembretes esquecidos (TODO, (exemplo), (adicionar visual)).

Só usa a biblioteca padrão. Sai com código 1 se houver algum erro; avisos não
alteram o código de saída.
"""

import ast
import re
import sys
from pathlib import Path

CAMPOS = ['titulo', 'artigo', 'serie', 'status', 'duracao_alvo', 'data', 'youtube']
STATUS_VALIDOS = ['ideia', 'roteiro', 'animando', 'editando', 'publicado']
STATUS_CORTE = {'ideia', 'renderizado', 'publicado'}
# Campos que podem ficar vazios antes da publicação.
OBRIGATORIOS_AO_PUBLICAR = ['titulo', 'duracao_alvo', 'data', 'youtube']
LEMBRETES = ['TODO', '(exemplo)', '(adicionar visual)']

CENA = re.compile(r'^##\s+Cena:\s*(.*?)\s*$')
IDENTIFICADOR = re.compile(r'^[A-Za-z_]\w*$')
DATA = re.compile(r'^\d{4}-\d{2}-\d{2}$')


# ---------------------------------------------------------------- leitura


def sem_aspas(valor):
    if len(valor) >= 2 and valor[0] == valor[-1] and valor[0] in '"\'':
        return valor[1:-1]
    return valor


def ler_frontmatter(linhas):
    """Devolve (campos, índice da primeira linha do corpo). campos é None se não houver frontmatter."""
    if not linhas or linhas[0].strip() != '---':
        return None, 0
    campos = {}
    for i, linha in enumerate(linhas[1:], start=1):
        if linha.strip() == '---':
            return campos, i + 1
        m = re.match(r'^([A-Za-z_]\w*)\s*:\s*(.*)$', linha)
        if m:
            campos[m.group(1)] = sem_aspas(m.group(2).strip())
    return None, 0


def mascarar_markdown(linhas):
    """Troca comentários HTML, blocos de código e código inline por linhas vazias ou espaços.

    Assim as instruções dos templates (dentro de <!-- -->) não contam como cenas nem lembretes.
    """
    resultado = []
    em_codigo = em_comentario = False
    for linha in linhas:
        if em_comentario:
            if '-->' in linha:
                em_comentario = False
                linha = linha.split('-->', 1)[1]
            else:
                resultado.append('')
                continue
        if linha.lstrip().startswith(('```', '~~~')):
            em_codigo = not em_codigo
            resultado.append('')
            continue
        if em_codigo:
            resultado.append('')
            continue
        linha = re.sub(r'<!--.*?-->', '', linha)
        if '<!--' in linha:
            linha = linha.split('<!--', 1)[0]
            em_comentario = True
        resultado.append(re.sub(r'`[^`]*`', lambda m: ' ' * len(m.group(0)), linha))
    return resultado


# ---------------------------------------------------------------- video.md


def checar_frontmatter(campos, erros, avisos):
    if campos is None:
        erros.append('video.md: frontmatter ausente ou não fechado com "---"')
        return None
    for campo in CAMPOS:
        if campo not in campos:
            erros.append(f'video.md: campo "{campo}" ausente no frontmatter')

    status = campos.get('status', '')
    if status not in STATUS_VALIDOS:
        erros.append(
            f'video.md: status "{status}" inválido (use {", ".join(STATUS_VALIDOS)})'
        )

    if status == 'publicado':
        for campo in OBRIGATORIOS_AO_PUBLICAR:
            if not campos.get(campo):
                erros.append(f'video.md: campo "{campo}" vazio num vídeo publicado')

    duracao = campos.get('duracao_alvo', '')
    if duracao and not re.match(r'^\d+([.,]\d+)?$', duracao):
        erros.append(f'video.md: duracao_alvo "{duracao}" não é um número de minutos')

    data = campos.get('data', '')
    if data and not DATA.match(data):
        erros.append(f'video.md: data "{data}" fora do formato AAAA-MM-DD')

    if not campos.get('titulo'):
        avisos.append('video.md: titulo vazio')
    return status


def ler_cenas(arquivo, corpo, inicio, erros, avisos, status, partes):
    """Devolve {nome: linha} dos blocos "## Cena:" e confere as partes de cada um
    (Narração/Visual no video.md, Artigo/Visual no plano.md).
    """
    cenas = {}
    blocos = []
    for n, linha in enumerate(corpo[inicio:], start=inicio + 1):
        m = CENA.match(linha)
        if not m:
            continue
        nome = m.group(1)
        if not IDENTIFICADOR.match(nome):
            erros.append(
                f'{arquivo}, linha {n}: "## Cena: {nome}" não é um nome de classe válido'
            )
            continue
        if nome in cenas:
            erros.append(
                f'{arquivo}, linha {n}: cena "{nome}" repetida (primeira na linha {cenas[nome]})'
            )
            continue
        cenas[nome] = n
        blocos.append((nome, n))

    # As partes só são cobradas a partir do status "roteiro".
    if status in (None, 'ideia'):
        return cenas
    limites = [n for _, n in blocos] + [len(corpo) + 1]
    for (nome, n), fim in zip(blocos, limites[1:], strict=True):
        texto = '\n'.join(corpo[n : fim - 1])
        for parte in partes:
            if not re.search(rf'\*\*{parte}:?\*\*', texto):
                avisos.append(f'{arquivo}, cena "{nome}": falta o bloco **{parte}:**')
    return cenas


# ---------------------------------------------------------------- cenas.py


def nome_base(no):
    if isinstance(no, ast.Name):
        return no.id
    if isinstance(no, ast.Attribute):
        return no.attr
    return ''


def ler_classes_de_cena(arvore):
    """Classes de cena: herdam de Parte, de algo terminado em "Scene" (Scene,
    MovingCameraScene...) ou de outra classe de cena do mesmo arquivo. Classes que
    começam com "_" são auxiliares e ficam de fora, assim como a que herda de
    VideoCompleto (o vídeo inteiro, que junta as partes).
    """
    classes = {no.name: no for no in arvore.body if isinstance(no, ast.ClassDef)}
    de_cena = set()
    mudou = True
    while mudou:
        mudou = False
        for nome, no in classes.items():
            if nome in de_cena:
                continue
            bases = [nome_base(b) for b in no.bases]
            if 'VideoCompleto' in bases:
                continue
            if any(b.endswith('Scene') or b == 'Parte' or b in de_cena for b in bases):
                de_cena.add(nome)
                mudou = True
    return {nome: classes[nome].lineno for nome in de_cena if not nome.startswith('_')}


def ler_assets(arvore):
    """Caminhos de assets/ citados em cenas.py, com a linha.

    Reconhece strings com "assets/" (ex.: "assets/logo.svg" ou
    Path(__file__).parent / "assets/logo.svg") e o padrão ASSETS / "logo.svg".
    """
    encontrados = []
    for no in ast.walk(arvore):
        if isinstance(no, ast.Constant) and isinstance(no.value, str):
            valor = no.value.replace('\\', '/')
            if 'assets/' in valor and '\n' not in valor:
                caminho = valor[valor.index('assets/') :]
                encontrados.append((caminho, no.lineno))
        elif (
            isinstance(no, ast.BinOp)
            and isinstance(no.op, ast.Div)
            and isinstance(no.left, ast.Name)
            and no.left.id == 'ASSETS'
            and isinstance(no.right, ast.Constant)
            and isinstance(no.right.value, str)
        ):
            encontrados.append(
                ('assets/' + no.right.value.replace('\\', '/'), no.lineno)
            )
    return encontrados


# ---------------------------------------------------------------- cortes.md


def celulas(linha):
    return [c.strip() for c in linha.strip().strip('|').split('|')]


def ler_cortes(corpo):
    """Devolve a lista de (linha, {coluna: valor}) da tabela de cortes."""
    cabecalho = None
    linhas = []
    for n, linha in enumerate(corpo, start=1):
        if not linha.strip().startswith('|'):
            continue
        cols = celulas(linha)
        if cabecalho is None:
            cabecalho = [c.lower() for c in cols]
            continue
        if all(re.match(r'^:?-+:?$', c) for c in cols if c):
            continue
        linhas.append((n, dict(zip(cabecalho, cols, strict=False))))
    return cabecalho or [], linhas


def checar_cortes(corpo, cenas, fonte_cenas, erros):
    cabecalho, linhas = ler_cortes(corpo)
    if not cabecalho:
        return 0
    col_cenas = next((c for c in cabecalho if c.startswith('cena')), None)
    col_status = next((c for c in cabecalho if c.startswith('status')), None)
    if col_cenas is None:
        erros.append('cortes.md: a tabela não tem a coluna "Cenas"')
        return len(linhas)
    for n, linha in linhas:
        nomes = [
            c.strip().strip('`') for c in re.split(r'[,;]', linha.get(col_cenas, ''))
        ]
        nomes = [c for c in nomes if c]
        if not nomes:
            erros.append(f'cortes.md, linha {n}: corte sem cenas')
        for nome in nomes:
            if nome not in cenas:
                erros.append(
                    f'cortes.md, linha {n}: cena "{nome}" não existe em {fonte_cenas}'
                )
        status = linha.get(col_status, '') if col_status else ''
        if status and status not in STATUS_CORTE:
            erros.append(
                f'cortes.md, linha {n}: status "{status}" inválido (use {", ".join(sorted(STATUS_CORTE))})'
            )
    return len(linhas)


# ---------------------------------------------------------------- lembretes


def checar_lembretes(nome_arquivo, linhas, erros):
    for n, linha in enumerate(linhas, start=1):
        for lembrete in LEMBRETES:
            if lembrete in linha:
                erros.append(
                    f'{nome_arquivo}, linha {n}: lembrete esquecido {lembrete}'
                )


# ---------------------------------------------------------------- principal


def main():
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) != 2:
        print('uso: python scripts/checagens.py <pasta do vídeo>')
        return 2
    pasta = Path(sys.argv[1])
    if pasta.is_file():
        pasta = pasta.parent
    video = pasta / 'video.md'
    if not video.is_file():
        print(f'video.md não encontrado em {pasta}')
        return 2

    erros, avisos = [], []

    # video.md
    linhas = video.read_text(encoding='utf-8').splitlines()
    campos, inicio = ler_frontmatter(linhas)
    status = checar_frontmatter(campos, erros, avisos)
    corpo = mascarar_markdown(linhas)
    cenas = ler_cenas(
        'video.md', corpo, inicio, erros, avisos, status, ('Narração', 'Visual')
    )
    checar_lembretes('video.md', corpo, erros)
    fonte_cenas = 'video.md'

    # plano.md: lista de cenas quando o vídeo segue o artigo.
    arquivo_plano = pasta / 'plano.md'
    if arquivo_plano.is_file():
        corpo_plano = mascarar_markdown(
            arquivo_plano.read_text(encoding='utf-8').splitlines()
        )
        checar_lembretes('plano.md', corpo_plano, erros)
        cenas_plano = ler_cenas(
            'plano.md', corpo_plano, 0, erros, avisos, status, ('Artigo', 'Visual')
        )
        if cenas and cenas_plano:
            avisos.append(
                'video.md e plano.md têm blocos "## Cena:"; vale o video.md e o plano.md foi ignorado'
            )
        elif cenas_plano:
            cenas = cenas_plano
            fonte_cenas = 'plano.md'
            if not campos or not campos.get('artigo'):
                avisos.append(
                    'plano.md em uso, mas o campo "artigo" do video.md está vazio'
                )

    # cenas.py
    arquivo_cenas = pasta / 'cenas.py'
    classes = {}
    if not arquivo_cenas.is_file():
        (erros if cenas else avisos).append('cenas.py não encontrado')
    else:
        fonte = arquivo_cenas.read_text(encoding='utf-8')
        try:
            arvore = ast.parse(fonte, filename=str(arquivo_cenas))
        except SyntaxError as e:
            erros.append(f'cenas.py, linha {e.lineno}: erro de sintaxe: {e.msg}')
            arvore = None
        if arvore is not None:
            classes = ler_classes_de_cena(arvore)
            for nome, n in cenas.items():
                if nome not in classes:
                    erros.append(
                        f'{fonte_cenas}, linha {n}: cena "{nome}" sem classe em cenas.py'
                    )
            for nome, n in sorted(classes.items(), key=lambda x: x[1]):
                if nome not in cenas:
                    erros.append(
                        f'cenas.py, linha {n}: classe "{nome}" não aparece em {fonte_cenas}'
                    )
            # As partes rodam na ordem em que aparecem no arquivo (estilo/partes.py).
            ordem_codigo = [c for c, _ in sorted(classes.items(), key=lambda x: x[1])]
            ordem_roteiro = [c for c in cenas if c in classes]
            if [c for c in ordem_codigo if c in cenas] != ordem_roteiro:
                avisos.append(
                    f'as classes de cenas.py não estão na ordem de {fonte_cenas} '
                    '(o vídeo segue a ordem do arquivo)'
                )
            for caminho, n in ler_assets(arvore):
                if not (pasta / caminho).exists():
                    erros.append(
                        f'cenas.py, linha {n}: asset não encontrado: {caminho}'
                    )
        checar_lembretes('cenas.py', fonte.splitlines(), erros)

    # cortes.md
    arquivo_cortes = pasta / 'cortes.md'
    total_cortes = 0
    if not arquivo_cortes.is_file():
        avisos.append('cortes.md não encontrado')
    else:
        corpo_cortes = mascarar_markdown(
            arquivo_cortes.read_text(encoding='utf-8').splitlines()
        )
        total_cortes = checar_cortes(corpo_cortes, cenas, fonte_cenas, erros)
        checar_lembretes('cortes.md', corpo_cortes, erros)

    print(f'Checagens: {pasta}')
    print(
        f'  status: {status or "?"} | cenas ({fonte_cenas}): {len(cenas)} | classes em cenas.py: {len(classes)} '
        f'| cortes: {total_cortes}'
    )
    print(f'  erros: {len(erros)} | avisos: {len(avisos)}')
    for e in erros:
        print(f'  [ERRO]  {e}')
    for a in avisos:
        print(f'  [AVISO] {a}')
    if not erros and not avisos:
        print('  tudo certo')
    return 1 if erros else 0


if __name__ == '__main__':
    sys.exit(main())

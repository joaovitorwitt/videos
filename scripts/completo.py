"""Monta a versão completa de um vídeo juntando as cenas na ordem do roteiro.

Uso (normalmente pelo run.sh, que renderiza as cenas antes):
    python scripts/completo.py cenas <pasta>
        imprime os nomes das cenas, um por linha, na ordem do video.md
        (ou do plano.md, se o video.md não tiver blocos "## Cena:").
    python scripts/completo.py juntar <pasta> <pasta dos mp4> <saída.mp4>
        junta <pasta dos mp4>/<Cena>.mp4 na ordem das cenas em um único arquivo.

A junção copia os pacotes de vídeo sem reencodar (rápido e sem perda), o que
funciona porque todas as cenas saem do Manim com o mesmo codec, resolução e fps.
"""

import sys
from pathlib import Path

import av
from checagens import CENA, ler_frontmatter, mascarar_markdown


def ordem_das_cenas(pasta):
    """Nomes das cenas na ordem do roteiro: video.md e, se ele não tiver cenas, plano.md."""
    for nome in ('video.md', 'plano.md'):
        arquivo = Path(pasta) / nome
        if not arquivo.exists():
            continue
        linhas = arquivo.read_text(encoding='utf-8').splitlines()
        if nome == 'video.md':
            _, inicio = ler_frontmatter(linhas)
            linhas = linhas[inicio:]
        cenas = [m.group(1) for m in map(CENA.match, mascarar_markdown(linhas)) if m]
        if cenas:
            return cenas
    return []


def juntar(arquivos, saida):
    """Concatena os mp4 em `saida`, deslocando os tempos de cada um pelo fim do anterior."""
    saida.parent.mkdir(parents=True, exist_ok=True)
    with av.open(str(saida), 'w') as destino:
        stream = None
        deslocamento = 0  # em unidades do time_base do stream de saída
        for arquivo in arquivos:
            with av.open(str(arquivo)) as origem:
                entrada = origem.streams.video[0]
                if stream is None:
                    stream = destino.add_stream_from_template(entrada)
                fim = deslocamento
                for pacote in origem.demux(entrada):
                    if pacote.dts is None:  # pacote vazio que fecha o arquivo
                        continue
                    # Converte os tempos para o time_base de saída e soma o deslocamento.
                    pts = pacote.pts if pacote.pts is not None else pacote.dts
                    escala = entrada.time_base / stream.time_base
                    pacote.pts = int(pts * escala) + deslocamento
                    pacote.dts = int(pacote.dts * escala) + deslocamento
                    duracao = int((pacote.duration or 0) * escala)
                    fim = max(fim, pacote.pts + duracao)
                    pacote.stream = stream
                    destino.mux(pacote)
                deslocamento = fim


def main(argv):
    if len(argv) >= 2 and argv[0] == 'cenas':
        cenas = ordem_das_cenas(argv[1])
        if not cenas:
            print(
                f'Nenhuma cena em {argv[1]}/video.md nem em plano.md', file=sys.stderr
            )
            return 1
        print('\n'.join(cenas))
        return 0

    if len(argv) == 4 and argv[0] == 'juntar':
        pasta, videos, saida = argv[1], Path(argv[2]), Path(argv[3])
        cenas = ordem_das_cenas(pasta)
        faltando = [c for c in cenas if not (videos / f'{c}.mp4').exists()]
        if faltando:
            print(f'Faltam renders: {", ".join(faltando)}', file=sys.stderr)
            return 1
        juntar([videos / f'{c}.mp4' for c in cenas], saida)
        with av.open(str(saida)) as v:
            minutos = v.duration / av.time_base / 60
        print(f'{saida} ({len(cenas)} cenas, {minutos:.1f} min)')
        return 0

    print(__doc__, file=sys.stderr)
    return 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

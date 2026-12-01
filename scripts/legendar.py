"""Desenha as legendas-guia (.srt) na tela, numa cópia do vídeo.

Uso (normalmente pelo `./run.sh render <pasta> --legenda`):
    python scripts/legendar.py <vídeo.mp4> <legendas.srt> <saída.mp4>

As legendas-guia não entram no vídeo final (ver estilo/legendas.py): esta cópia
serve só para gravar a narração olhando para elas. O vídeo é reencodado, porque
o texto entra nos quadros.
"""

import datetime
import sys
from fractions import Fraction
from pathlib import Path

import av
import numpy as np
import srt
from PIL import Image, ImageDraw, ImageFont


def _fonte(tamanho):
    for nome in ('arial.ttf', 'DejaVuSans.ttf', 'Arial.ttf'):
        try:
            return ImageFont.truetype(nome, tamanho)
        except OSError:
            continue
    return ImageFont.load_default(tamanho)


def _faixa(texto, largura, altura):
    """Imagem RGBA da legenda: texto branco quebrado em linhas, sobre uma faixa escura."""
    tamanho = max(14, round(min(largura, altura) * 0.045))
    fonte = _fonte(tamanho)
    medir = ImageDraw.Draw(Image.new('RGBA', (1, 1)))
    limite = 0.9 * largura
    linhas, atual = [], ''
    for palavra in texto.split():
        tentativa = f'{atual} {palavra}'.strip()
        if atual and medir.textlength(tentativa, font=fonte) > limite:
            linhas.append(atual)
            atual = palavra
        else:
            atual = tentativa
    linhas.append(atual)

    folga = round(tamanho * 0.4)
    altura_linha = round(tamanho * 1.25)
    w = round(max(medir.textlength(linha, font=fonte) for linha in linhas)) + 2 * folga
    h = altura_linha * len(linhas) + 2 * folga
    faixa = Image.new('RGBA', (w, h), (0, 0, 0, 180))
    desenho = ImageDraw.Draw(faixa)
    for i, linha in enumerate(linhas):
        x = (w - desenho.textlength(linha, font=fonte)) / 2
        desenho.text((x, folga + i * altura_linha), linha, font=fonte, fill='white')
    return np.asarray(faixa, dtype=np.float32)


def queimar(entrada, legendas, saida):
    """Copia `entrada` para `saida` com as legendas desenhadas na parte de baixo do quadro."""
    with av.open(str(entrada)) as origem, av.open(str(saida), 'w') as destino:
        ent = origem.streams.video[0]
        fps = ent.average_rate
        largura, altura = ent.codec_context.width, ent.codec_context.height
        sai = destino.add_stream('libx264', rate=fps)
        sai.width, sai.height, sai.pix_fmt = largura, altura, 'yuv420p'
        sai.options = {'crf': '20'}
        faixas = {}  # índice da legenda -> imagem RGBA (cada uma é desenhada uma vez)
        atual = 0
        for n, quadro in enumerate(origem.decode(ent)):
            t = datetime.timedelta(seconds=float(quadro.pts * ent.time_base))
            while atual < len(legendas) and legendas[atual].end <= t:
                atual += 1
            imagem = quadro.to_ndarray(format='rgb24')
            if atual < len(legendas) and legendas[atual].start <= t:
                if atual not in faixas:
                    faixas[atual] = _faixa(legendas[atual].content, largura, altura)
                faixa = faixas[atual]
                h, w = faixa.shape[:2]
                y = altura - h - round(altura * 0.03)
                x = (largura - w) // 2
                regiao = imagem[y : y + h, x : x + w].astype(np.float32)
                alfa = faixa[..., 3:] / 255
                regiao = regiao * (1 - alfa) + faixa[..., :3] * alfa
                imagem[y : y + h, x : x + w] = regiao.astype(np.uint8)
            novo = av.VideoFrame.from_ndarray(imagem, format='rgb24')
            novo.pts, novo.time_base = n, Fraction(1) / fps
            for pacote in sai.encode(novo):
                destino.mux(pacote)
        for pacote in sai.encode():
            destino.mux(pacote)


def main(argv):
    if len(argv) != 3:
        print(__doc__, file=sys.stderr)
        return 1
    video, legendas, saida = (Path(a) for a in argv)
    if not legendas.exists():
        print(f'Sem legendas-guia ({legendas} não existe).', file=sys.stderr)
        return 1
    queimar(video, list(srt.parse(legendas.read_text(encoding='utf-8'))), saida)
    print(saida)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

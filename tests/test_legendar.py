"""scripts/legendar.py sobre um vídeo curto gerado no próprio teste."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import av
import numpy as np

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts' / 'legendar.py'
LARGURA, ALTURA, FPS, QUADROS = 320, 180, 10, 20
CINZA = 128
# A legenda vai de 0,5 s a 1,2 s: quadros 5 a 11.
SRT = '1\n00:00:00,500 --> 00:00:01,200\numa legenda de teste\n'
COM_LEGENDA = set(range(5, 12))


def gerar_video(caminho):
    with av.open(str(caminho), 'w') as destino:
        fluxo = destino.add_stream('libx264', rate=FPS)
        fluxo.width, fluxo.height, fluxo.pix_fmt = LARGURA, ALTURA, 'yuv420p'
        imagem = np.full((ALTURA, LARGURA, 3), CINZA, dtype=np.uint8)
        for _ in range(QUADROS):
            quadro = av.VideoFrame.from_ndarray(imagem, format='rgb24')
            for pacote in fluxo.encode(quadro):
                destino.mux(pacote)
        for pacote in fluxo.encode():
            destino.mux(pacote)


def ler_quadros(caminho):
    with av.open(str(caminho)) as origem:
        return [q.to_ndarray(format='rgb24') for q in origem.decode(video=0)]


class TestLegendar(unittest.TestCase):
    def test_faixa_so_durante_a_legenda(self):
        with tempfile.TemporaryDirectory() as tmp:
            entrada, legendas, saida = (
                Path(tmp) / nome for nome in ('v.mp4', 'v.srt', 'saida.mp4')
            )
            gerar_video(entrada)
            legendas.write_text(SRT, encoding='utf-8')
            resultado = subprocess.run(
                [sys.executable, str(SCRIPT), str(entrada), str(legendas), str(saida)],
                capture_output=True,
            )
            self.assertEqual(resultado.returncode, 0, resultado.stderr)
            antes, depois = ler_quadros(entrada), ler_quadros(saida)

        self.assertEqual(len(depois), len(antes))
        self.assertEqual(depois[0].shape, antes[0].shape)
        # A faixa fica na parte de baixo; com folga para a perda da compressão.
        diferentes = {
            n
            for n, (a, d) in enumerate(zip(antes, depois, strict=True))
            if np.abs(a.astype(int) - d.astype(int))[ALTURA * 3 // 4 :].max() > 40
        }
        self.assertEqual(diferentes, COM_LEGENDA)


if __name__ == '__main__':
    unittest.main()

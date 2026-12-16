"""scripts/checagens.py sobre pastas de vídeo montadas no próprio teste."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts' / 'checagens.py'


def video_md(cenas=('Primeira', 'Segunda'), status='animando'):
    blocos = ''.join(
        f'## Cena: {nome}\n\n**Narração:**\nfala.\n\n**Visual:**\ntela.\n\n'
        for nome in cenas
    )
    return (
        '---\ntitulo: "Um vídeo"\nartigo: ""\nserie: ""\n'
        f'status: {status}\nduracao_alvo: 5\ndata: ""\nyoutube: ""\n---\n\n{blocos}'
    )


def cenas_py(classes=('Primeira', 'Segunda'), extra=''):
    return ''.join(f'class {nome}(Parte):\n    pass\n\n\n' for nome in classes) + extra


class TestChecagens(unittest.TestCase):
    def checar(self, video=None, cenas=None, assets=()):
        with tempfile.TemporaryDirectory() as tmp:
            pasta = Path(tmp)
            (pasta / 'video.md').write_text(video or video_md(), encoding='utf-8')
            (pasta / 'cenas.py').write_text(cenas or cenas_py(), encoding='utf-8')
            (pasta / 'cortes.md').write_text('', encoding='utf-8')
            (pasta / 'assets').mkdir()
            for nome in assets:
                (pasta / 'assets' / nome).write_text('', encoding='utf-8')
            resultado = subprocess.run(
                [sys.executable, str(SCRIPT), str(pasta)],
                capture_output=True,
                encoding='utf-8',
            )
        return resultado.returncode, resultado.stdout

    def test_video_valido(self):
        codigo, saida = self.checar(
            cenas=cenas_py(extra="LOGO = ASSETS / 'logo.svg'\n"), assets=['logo.svg']
        )
        self.assertEqual(codigo, 0, saida)
        self.assertIn('tudo certo', saida)

    def test_cena_sem_classe(self):
        codigo, saida = self.checar(cenas=cenas_py(['Primeira']))
        self.assertEqual(codigo, 1, saida)
        self.assertIn('cena "Segunda" sem classe', saida)

    def test_classe_sem_cena(self):
        codigo, saida = self.checar(video=video_md(['Primeira']))
        self.assertEqual(codigo, 1, saida)
        self.assertIn('classe "Segunda" não aparece', saida)

    def test_ordem_trocada_e_um_aviso(self):
        codigo, saida = self.checar(cenas=cenas_py(['Segunda', 'Primeira']))
        self.assertEqual(codigo, 0, saida)
        self.assertIn('[AVISO] as classes de cenas.py não estão na ordem', saida)

    def test_asset_que_falta(self):
        codigo, saida = self.checar(
            cenas=cenas_py(extra="LOGO = ASSETS / 'logo.svg'\n")
        )
        self.assertEqual(codigo, 1, saida)
        self.assertIn('asset não encontrado: assets/logo.svg', saida)

    def test_campo_vazio_em_video_publicado(self):
        codigo, saida = self.checar(video=video_md(status='publicado'))
        self.assertEqual(codigo, 1, saida)
        self.assertIn('campo "youtube" vazio num vídeo publicado', saida)


if __name__ == '__main__':
    unittest.main()

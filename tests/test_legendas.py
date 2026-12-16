"""Ritmo das legendas-guia (estilo/legendas.py), sem o Manim."""

import importlib.util
import sys
import types
import unittest
from pathlib import Path
from unittest import mock

ARQUIVO = Path(__file__).resolve().parents[1] / 'estilo' / 'legendas.py'


class FadeOut:
    pass


def carregar_legendas():
    """Carrega o arquivo direto: importar o pacote estilo puxaria o Manim inteiro."""
    manim = types.ModuleType('manim')
    manim.FadeOut = FadeOut
    spec = importlib.util.spec_from_file_location('legendas_em_teste', ARQUIVO)
    modulo = importlib.util.module_from_spec(spec)
    with mock.patch.dict(sys.modules, {'manim': manim}):
        spec.loader.exec_module(modulo)
    return modulo


legendas = carregar_legendas()


class CenaFalsa:
    def __init__(self):
        self.time = 0.0
        self.inicios_dos_plays = []
        self.gravadas = []
        self.encerrada = False

    def play(self, *animacoes, run_time=1.0):
        self.inicios_dos_plays.append(self.time)
        self.time += run_time

    def wait(self, duration=1.0, stop_condition=None):
        self.time += duration

    def tear_down(self):
        self.encerrada = True

    def add_subcaption(self, content, duration, offset):
        # Como no Manim, o offset é relativo ao instante atual da cena.
        self.gravadas.append((content, self.time + offset, duration))


FALA = 'um dois três quatro cinco seis sete'
DURACAO = legendas.duracao_da_fala(FALA)


class TestEsperaDaFala(unittest.TestCase):
    def setUp(self):
        self.cena = CenaFalsa()
        legendas.legenda(self.cena, FALA)

    def test_espera_antes_da_proxima_legenda(self):
        self.cena.play(object())
        legendas.legenda(self.cena, 'outra fala')
        self.assertAlmostEqual(self.cena.time, DURACAO)

    def test_espera_antes_de_um_fade_out(self):
        self.cena.play(FadeOut())
        self.assertAlmostEqual(self.cena.inicios_dos_plays[0], DURACAO)

    def test_outras_animacoes_nao_esperam(self):
        self.cena.play(object())
        self.assertEqual(self.cena.inicios_dos_plays, [0.0])

    def test_wait_nao_passa_do_fim_da_fala(self):
        self.cena.wait(10)
        self.assertAlmostEqual(self.cena.time, DURACAO)

    def test_wait_depois_da_fala_deixa_so_um_respiro(self):
        self.cena.play(object(), run_time=10)
        self.cena.wait(5)
        self.assertAlmostEqual(self.cena.time, 10 + legendas.RESPIRO)


class TestTemposGravados(unittest.TestCase):
    def test_legendas_nao_se_sobrepoem(self):
        cena = CenaFalsa()
        falas = [FALA, 'curta', 'mais uma fala de cinco']
        for fala in falas:
            legendas.legenda(cena, fala)
            cena.play(object())
        cena.tear_down()

        self.assertTrue(cena.encerrada)
        self.assertEqual([texto for texto, _, _ in cena.gravadas], falas)
        for (_, inicio, duracao), (_, proximo, _) in zip(
            cena.gravadas, cena.gravadas[1:], strict=False
        ):
            self.assertGreater(duracao, 0)
            self.assertLessEqual(inicio + duracao, proximo + 1e-9)
        _, inicio, duracao = cena.gravadas[-1]
        self.assertAlmostEqual(inicio + duracao, cena.time)


if __name__ == '__main__':
    unittest.main()

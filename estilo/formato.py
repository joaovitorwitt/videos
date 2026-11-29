"""Posicionamento relativo ao quadro atual, para a mesma cena funcionar em 16:9 e 9:16.

O Manim mantém a altura do quadro em 8 unidades e ajusta a largura pela proporção
da resolução: 14,2 unidades em 16:9 e 4,5 em 9:16. Por isso coordenadas fixas
(ex.: `.shift(5 * LEFT)`) que funcionam no horizontal saem do quadro no vertical.

Todas as funções leem `config` na hora da chamada, então use-as dentro de
`construct()`, nunca no nível do módulo (o --vertical só é aplicado no render).
"""

import numpy as np
from manim import DOWN, RIGHT, Mobject, config

MARGEM = 0.06  # fração do menor lado do quadro


def largura():
    return config.frame_width


def altura():
    return config.frame_height


def vertical():
    """True quando o render é em retrato (9:16, os cortes)."""
    return config.frame_height > config.frame_width


def conforme(horizontal, vertical_):
    """Devolve um dos dois valores conforme a orientação do render.

    Ex.: `font_size=conforme(48, 36)`, `direcao=conforme(RIGHT, DOWN)`.
    """
    return vertical_ if vertical() else horizontal


def margem(fracao=MARGEM):
    """Margem em unidades do Manim, proporcional ao menor lado do quadro."""
    return fracao * min(config.frame_width, config.frame_height)


def ponto(x, y):
    """Ponto do quadro em coordenadas relativas: x e y de -1 (borda esquerda/baixo) a 1.

    `ponto(0, 0)` é o centro; `ponto(0, 0.8)` fica perto do topo em qualquer formato.
    """
    return np.array([x * config.frame_width / 2, y * config.frame_height / 2, 0])


def borda(direcao, fracao_margem=MARGEM):
    """Ponto na borda do quadro (UP, DOWN, LEFT, RIGHT, UL, UR...), já descontada a margem."""
    m = margem(fracao_margem)
    x = direcao[0] * (config.frame_width / 2 - m)
    y = direcao[1] * (config.frame_height / 2 - m)
    return np.array([x, y, 0])


def encostar(mob: Mobject, direcao, fracao_margem=MARGEM):
    """Encosta o objeto na borda ou no canto do quadro, respeitando a margem.

    Equivale a `to_edge`/`to_corner`, mas com margem proporcional ao quadro.
    """
    return mob.move_to(borda(direcao, fracao_margem), aligned_edge=direcao)


def caber(mob: Mobject, largura_max=0.9, altura_max=0.9):
    """Reduz o objeto (nunca aumenta) para caber numa fração da largura e da altura do quadro."""
    fator = min(
        1,
        largura_max * config.frame_width / max(mob.width, 1e-6),
        altura_max * config.frame_height / max(mob.height, 1e-6),
    )
    return mob.scale(fator)


def lado_a_lado():
    """Direção para distribuir objetos: em linha no 16:9, em coluna no 9:16.

    Uso: `VGroup(a, b).arrange(lado_a_lado(), buff=...)`.
    """
    return DOWN if vertical() else RIGHT


__all__ = [
    'MARGEM',
    'largura',
    'altura',
    'vertical',
    'conforme',
    'margem',
    'ponto',
    'borda',
    'encostar',
    'caber',
    'lado_a_lado',
]

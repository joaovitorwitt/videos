"""Peças de tela usadas por vários vídeos: cabeçalho de seção, textos com quebra
centralizada, fórmulas, reta numérica, enunciados de axioma e passos de prova.

Saíram do cenas.py do vídeo dos axiomas quando ele foi dividido em três vídeos.
"""

from manim import *

from . import formato
from .cores import DESTAQUE, ERRO, PRIMARIA, TEXTO, TEXTO_SUAVE
from .formato import borda, caber, conforme, encostar, vertical


def cabecalho(texto):
    """Título da seção do artigo, encostado no topo do quadro.

    Se não couber na largura (comum no 9:16), quebra em duas linhas no espaço
    mais perto do meio, em vez de encolher a letra.
    """
    t = quebrado(texto, conforme(44, 36), DESTAQUE)
    caber(t, largura_max=0.9, altura_max=0.15)
    return encostar(t, UP)


def quebrado(texto, font_size, color=TEXTO, **kwargs):
    """Mesmo que linhas(); mantido pelo nome, que deixa a intenção clara."""
    return linhas(texto, font_size, color, **kwargs)


def nota(texto, font_size=None, color=TEXTO_SUAVE, **kwargs):
    """Texto secundário (datas, legendas). Quebras '\\n' ficam centralizadas."""
    return linhas(texto, font_size or conforme(30, 26), color, **kwargs)


def _partir(linha, font_size, largura, **kwargs):
    """Divide uma linha em duas, no espaço mais perto do meio, se ela não couber."""
    palavras = linha.split(' ')
    if len(palavras) < 2 or Text(linha, font_size=font_size, **kwargs).width <= largura:
        return [linha]
    meio = min(
        range(1, len(palavras)),
        key=lambda i: abs(len(' '.join(palavras[:i])) - len(linha) / 2),
    )
    return [' '.join(palavras[:meio]), ' '.join(palavras[meio:])]


def linhas(texto, font_size, color=TEXTO, **kwargs):
    """Text com as linhas (quebradas com '\\n') centralizadas.

    O Text do Manim alinha linhas quebradas à esquerda; aqui cada linha é um
    Text e o VGroup as empilha centralizadas. Uma linha mais larga que o quadro
    é partida em duas (comum no 9:16) antes de, em último caso, encolher.
    """
    largura = 0.92 * formato.largura()
    pedacos = [
        p for t in texto.split('\n') for p in _partir(t, font_size, largura, **kwargs)
    ]
    partes = [Text(t, font_size=font_size, color=color, **kwargs) for t in pedacos]
    grupo = VGroup(*partes).arrange(DOWN, buff=0.15 * font_size / 36)
    return caber(grupo, largura_max=0.92)


def no_espaco(mob, acima, buff=0.4, largura_max=0.9):
    """Encaixa o objeto no espaço livre entre `acima` (ex.: o cabeçalho) e a borda
    de baixo: reduz se não couber e centraliza nesse espaço."""
    topo = acima.get_bottom()[1] - buff
    base = borda(DOWN)[1]
    fator = min(1, (topo - base) / max(mob.height, 1e-6))
    fator = min(fator, largura_max * formato.largura() / max(mob.width, 1e-6))
    mob.scale(fator)
    return mob.move_to([0, (topo + base) / 2, 0])


def riscar(alvo, escala=1.1):
    """Animação de um X vermelho sobre o objeto."""
    return Create(Cross(alvo, stroke_color=ERRO, stroke_width=8, scale_factor=escala))


def limpar(cena):
    """Some com tudo o que está na tela."""
    if cena.mobjects:
        cena.play(*(FadeOut(m) for m in cena.mobjects), run_time=0.6)


def formula(tex, font_size=None, color=TEXTO, **kwargs):
    """MathTex com o tamanho padrão do vídeo."""
    return MathTex(tex, font_size=font_size or conforme(56, 44), color=color, **kwargs)


def reta(x_min, x_max, largura=0.85, font_size=None, **kwargs):
    """Reta numérica com os inteiros marcados, ocupando uma fração da largura do quadro."""
    return NumberLine(
        x_range=[x_min, x_max, 1],
        length=largura * formato.largura(),
        include_numbers=True,
        font_size=font_size or conforme(36, 30),
        color=TEXTO_SUAVE,
        **kwargs,
    )


def enunciado(nome, quantificador, tex, tipo='Axioma.'):
    """Bloco do enunciado: tipo e nome, quantificador ("para quaisquer...") e a fórmula."""
    cabeca = VGroup(linhas(tipo, conforme(32, 28), DESTAQUE))
    if nome:
        cabeca.add(quebrado(nome, conforme(32, 28), PRIMARIA))
    cabeca.arrange(RIGHT, buff=0.2)
    if cabeca.width > 0.9 * formato.largura():
        cabeca.arrange(DOWN, buff=0.1)
    partes = [cabeca]
    if quantificador:
        partes.append(formula(quantificador, conforme(36, 30), TEXTO_SUAVE))
    partes.append(formula(tex, conforme(72, 56)))
    return VGroup(*partes).arrange(DOWN, buff=0.3)


def rotulo_parte(texto, cor):
    """Rótulo pequeno: 'Exemplo', 'Contraexemplo', 'Em palavras'."""
    return linhas(texto, conforme(30, 26), cor, weight=BOLD)


def passos_com_razao(passos, tamanho=None):
    """Linhas de uma prova: cada uma com a expressão e, ao lado (16:9) ou embaixo
    (9:16), a razão em texto. `passos` é uma lista de (tex, razão ou None)."""
    tamanho = tamanho or conforme(44, 34)
    linhas_ = VGroup()
    for tex, razao in passos:
        expr = formula(tex, tamanho)
        partes = [expr]
        if razao:
            partes.append(nota(razao, font_size=conforme(24, 20), color=TEXTO_SUAVE))
        if vertical():
            linhas_.add(VGroup(*partes).arrange(DOWN, buff=0.1))
        else:
            linhas_.add(VGroup(*partes).arrange(RIGHT, buff=0.5))
    linhas_.arrange(DOWN, buff=conforme(0.3, 0.3))
    if not vertical():
        # Expressões alinhadas à esquerda numa coluna; razões numa segunda coluna.
        x_expr = min(linha[0].get_left()[0] for linha in linhas_)
        largura_expr = max(linha[0].width for linha in linhas_)
        for linha in linhas_:
            linha[0].align_to([x_expr, 0, 0], LEFT)
            if len(linha) > 1:
                linha[1].next_to(
                    [x_expr + largura_expr, linha[0].get_y(), 0], RIGHT, buff=0.6
                )
    return linhas_

"""Peças reutilizáveis entre vídeos: citação, cartão de título, abertura e encerramento.

Versão inicial, para ajustar junto com a identidade visual. Tudo se adapta ao
quadro atual (16:9 ou 9:16) pelas funções de estilo.formato.
"""

from manim import DOWN, RIGHT, FadeIn, FadeOut, Scene, Text, VGroup, Write

from .cores import DESTAQUE, TEXTO, TEXTO_SUAVE
from .formato import caber, conforme

FONTE = ''  # vazio = fonte padrão do Pango; trocar quando a identidade visual estiver definida


def _texto(conteudo, font_size, color, **kwargs):
    if FONTE:
        kwargs.setdefault('font', FONTE)
    return Text(conteudo, font_size=font_size, color=color, **kwargs)


class Citacao(VGroup):
    """Citação centralizada com o autor embaixo, alinhado à direita.

    Quebre as linhas do texto com '\\n' onde quiser: a quebra é mantida e o
    bloco é reduzido para caber no quadro.
    """

    def __init__(self, texto, autor, font_size=None, **kwargs):
        font_size = font_size or conforme(34, 30)
        self.texto = _texto(texto, font_size, TEXTO, line_spacing=1.2)
        self.autor = _texto(f'— {autor}', font_size * 0.8, TEXTO_SUAVE, slant='ITALIC')
        self.autor.next_to(self.texto, DOWN, buff=0.5).align_to(self.texto, RIGHT)
        super().__init__(self.texto, self.autor, **kwargs)
        caber(self, largura_max=0.85, altura_max=0.7)

    def animar(self, cena: Scene, tempo_texto=3, pausa=2, tempo_autor=1.5):
        cena.play(Write(self.texto, run_time=tempo_texto))
        cena.wait(pausa)
        cena.play(FadeIn(self.autor, shift=0.2 * DOWN, run_time=tempo_autor))


def _centralizado(conteudo, font_size, color, **kwargs):
    """Texto com as linhas (quebradas com '\\n') centralizadas.

    O Text do Manim alinha as linhas à esquerda; aqui cada linha vira um Text
    e o VGroup as empilha centralizadas.
    """
    linhas = [
        _texto(linha, font_size, color, **kwargs) for linha in conteudo.split('\n')
    ]
    return VGroup(*linhas).arrange(DOWN, buff=0.2 * font_size / 48)


class CartaoTitulo(VGroup):
    """Título (e subtítulo opcional) centralizado, para abrir o vídeo ou um capítulo.

    Quebras de linha ('\\n') no título e no subtítulo ficam centralizadas.
    """

    def __init__(self, titulo, subtitulo=None, **kwargs):
        self.titulo = _centralizado(titulo, conforme(64, 52), DESTAQUE, weight='BOLD')
        partes = [self.titulo]
        self.subtitulo = None
        if subtitulo:
            self.subtitulo = _centralizado(subtitulo, conforme(32, 28), TEXTO_SUAVE)
            partes.append(self.subtitulo)
        super().__init__(*partes, **kwargs)
        self.arrange(DOWN, buff=0.4)
        caber(self, largura_max=0.85)


def abertura(cena: Scene, titulo, subtitulo=None, pausa=1.5):
    """Mostra o cartão de título e o remove. Devolve o cartão, se quiser reaproveitá-lo."""
    cartao = CartaoTitulo(titulo, subtitulo)
    cena.play(Write(cartao.titulo))
    if cartao.subtitulo:
        cena.play(FadeIn(cartao.subtitulo, shift=0.2 * DOWN))
    cena.wait(pausa)
    cena.play(FadeOut(cartao))
    return cartao


def encerramento(cena: Scene, mensagem='Obrigado por assistir!', detalhe=None, pausa=2):
    """Tela final: limpa a cena e mostra a mensagem (e um detalhe opcional, ex.: o site)."""
    if cena.mobjects:
        cena.play(*(FadeOut(m) for m in cena.mobjects))
    partes = VGroup(_texto(mensagem, conforme(48, 40), TEXTO))
    if detalhe:
        partes.add(_texto(detalhe, conforme(30, 26), TEXTO_SUAVE))
    partes.arrange(DOWN, buff=0.4)
    caber(partes, largura_max=0.85)
    cena.play(FadeIn(partes, shift=0.2 * DOWN))
    cena.wait(pausa)
    return partes


__all__ = ['Citacao', 'CartaoTitulo', 'abertura', 'encerramento']

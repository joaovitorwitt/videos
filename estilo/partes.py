"""Um vídeo, uma cena: as partes do roteiro rodam em sequência dentro da cena Video.

Cada bloco "## Cena: Nome" do roteiro (ou do plano.md) vira uma classe Nome(Parte)
em cenas.py, e a cena Video junta todas, na ordem em que aparecem no arquivo:

    class Abertura(Parte):
        def construct(self):
            ...

    class Contar(Parte):
        def construct(self):
            ...

    class Video(VideoCompleto):
        pass

O que se renderiza é a cena Video, então o vídeo sai inteiro e contínuo. Uma Parte
continua sendo uma Scene e pode ser renderizada sozinha para um teste rápido, mas
o produto é o Video.

Por dentro, o Video chama Parte.construct(self) de cada parte passando a si mesmo,
então self.play, self.wait etc. das partes acontecem todos na mesma cena.
"""

from manim import Scene

from .legendas import esperar_fala


class Parte(Scene):
    """Uma parte (bloco "## Cena:") do vídeo."""


class VideoCompleto(Scene):
    """Roda, em ordem, as Partes definidas no mesmo arquivo que a subclasse."""

    def construct(self):
        modulo = type(self).__module__
        partes = [p for p in Parte.__subclasses__() if p.__module__ == modulo]
        capitulos = []
        for parte in partes:
            capitulos.append((self.time, parte.__name__))
            parte.construct(self)
        esperar_fala(self)

        # Início de cada parte, no formato dos capítulos do YouTube.
        print('\nPartes (início):')
        for t, nome in capitulos:
            print(f'  {int(t) // 60}:{int(t) % 60:02d} {nome}')
        print(f'  total: {int(self.time) // 60}:{int(self.time) % 60:02d}\n')

from manim import *

from estilo.formato import caber


class InitialQuote(Scene):
    def construct(self):
        text = Text(
            'The more I think about language, the more it amazes\n'
            'me that people ever understand each other at all.',
            font_size=30,
        )

        author = Text('— Kurt Gödel')
        author.next_to(text, DOWN)

        # Reduz o conjunto para caber no quadro também no --vertical (9:16).
        caber(VGroup(text, author), largura_max=0.9)

        self.play(
            Write(text, run_time=3),
        )
        self.wait(3)
        self.play(Write(author, run_time=5))

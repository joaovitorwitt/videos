"""TexTemplate em português do Brasil, para acentos funcionarem em Tex e MathTex.

Importar o pacote `estilo` já define este template como padrão do Manim
(ver estilo/__init__.py), então não é preciso passar tex_template= nas cenas.

Pacotes LaTeX necessários além dos que o Manim já pede: babel-portuges e cm-super
(fontes vetoriais para a codificação T1). Ver o README.
"""

from manim import TexTemplate

PREAMBULO_PTBR = r"""
\usepackage[brazil]{babel}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{amsmath}
\usepackage{amssymb}
"""

TEX_PTBR = TexTemplate(preamble=PREAMBULO_PTBR)

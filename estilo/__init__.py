"""Identidade visual compartilhada pelos vídeos.

Uso em cenas.py:

    from manim import *
    from estilo import *

Importar o pacote aplica os padrões do canal ao Manim:
- o TexTemplate em pt-BR passa a ser o padrão de Tex e MathTex;
- a cor de fundo passa a ser cores.FUNDO.

O pacote é encontrado de qualquer pasta porque `./run.sh install` registra a
raiz do repositório no .venv (arquivo videos.pth).
"""

from manim import config

from . import cores, formato
from .componentes import CartaoTitulo, Citacao, abertura, encerramento
from .cores import (
    ALERTA,
    CORRETO,
    DESTAQUE,
    ERRO,
    FUNDO,
    GRADE,
    PRIMARIA,
    SECUNDARIA,
    TERCIARIA,
    TEXTO,
    TEXTO_SUAVE,
)
from .formato import (
    borda,
    caber,
    conforme,
    encostar,
    lado_a_lado,
    margem,
    ponto,
    vertical,
)
from .tex import TEX_PTBR

config.tex_template = TEX_PTBR
config.background_color = FUNDO

__all__ = [
    'cores',
    'formato',
    'TEX_PTBR',
    # cores
    'FUNDO',
    'TEXTO',
    'TEXTO_SUAVE',
    'GRADE',
    'PRIMARIA',
    'DESTAQUE',
    'SECUNDARIA',
    'TERCIARIA',
    'CORRETO',
    'ERRO',
    'ALERTA',
    # formato (largura/altura ficam em estilo.formato para não sombrear nomes comuns)
    'vertical',
    'conforme',
    'margem',
    'ponto',
    'borda',
    'encostar',
    'caber',
    'lado_a_lado',
    # componentes
    'Citacao',
    'CartaoTitulo',
    'abertura',
    'encerramento',
]

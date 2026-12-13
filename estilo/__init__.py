"""Identidade visual compartilhada pelos vídeos.

Uso em cenas.py:

    from manim import *
    from estilo import *

Importar o pacote aplica os padrões do canal ao Manim:
- o TexTemplate em pt-BR passa a ser o padrão de Tex e MathTex;
- a fonte de componentes.FONTE passa a ser o padrão de todo Text;
- a cor de fundo passa a ser cores.FUNDO.

O pacote é encontrado de qualquer pasta porque `./run.sh install` registra a
raiz do repositório no .venv (arquivo videos.pth).
"""

from manim import Text, config

from . import cores, formato
from .componentes import FONTE, CartaoTitulo, Citacao, abertura, encerramento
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
from .legendas import esperar_fala, legenda
from .partes import Parte, VideoCompleto
from .pecas import (
    cabecalho,
    enunciado,
    formula,
    limpar,
    linhas,
    no_espaco,
    nota,
    passos_com_razao,
    quebrado,
    reta,
    riscar,
    rotulo_parte,
)
from .tex import TEX_PTBR

Text.set_default(font=FONTE)
config.tex_template = TEX_PTBR
config.background_color = FUNDO

# O -r do Manim muda só a resolução em pixels e mantém o quadro em 14,2 x 8 unidades,
# então o render vertical sairia com o quadro horizontal. Mantendo a altura em 8, a
# largura passa a seguir a proporção dos pixels (4,5 unidades em 9:16). O Manim já leu
# o -r quando o cenas.py importa o estilo, por isso o ajuste vale para o render.
config.frame_width = config.frame_height * config.pixel_width / config.pixel_height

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
    # legendas-guia (não entram no vídeo final)
    'legenda',
    'esperar_fala',
    # um vídeo, uma cena
    'Parte',
    'VideoCompleto',
    # peças de tela (estilo/pecas.py)
    'cabecalho',
    'quebrado',
    'nota',
    'linhas',
    'no_espaco',
    'riscar',
    'limpar',
    'formula',
    'reta',
    'enunciado',
    'rotulo_parte',
    'passos_com_razao',
]

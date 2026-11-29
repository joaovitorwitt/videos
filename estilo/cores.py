"""Paleta do canal.

Inspirada na paleta do 3Blue1Brown: fundo escuro, azul, amarelo, verde e
vermelho saturados.

Use os nomes semânticos nas cenas (DESTAQUE, SECUNDARIA...), não os valores.
Assim, quando a paleta mudar, as cenas antigas mudam junto.
"""

from manim import ManimColor

# Base
FUNDO = ManimColor('#111318')  # manter igual ao background_color do manim.cfg
TEXTO = ManimColor('#ECECEC')
TEXTO_SUAVE = ManimColor('#9CA3AF')  # legendas, autores, notas
GRADE = ManimColor('#3B4252')  # eixos, grades, linhas de apoio

# Destaques
PRIMARIA = ManimColor('#58C4DD')  # cor principal dos objetos
DESTAQUE = ManimColor('#F7D96F')  # o que o espectador deve olhar agora
SECUNDARIA = ManimColor('#83C167')  # segundo objeto, contraste com PRIMARIA
TERCIARIA = ManimColor('#C792EA')  # terceiro objeto, quando precisar

# Significado
CORRETO = ManimColor('#83C167')
ERRO = ManimColor('#FC6255')
ALERTA = ManimColor('#F0AC5F')

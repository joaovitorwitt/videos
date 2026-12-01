from manim import *

from estilo import *


class Abertura(Parte):
    def construct(self):
        # 1. Epígrafe
        citacao = Citacao(
            'Deus criou os números inteiros;\ntodo o resto é obra do homem.',
            'Leopold Kronecker',
        )
        legenda(
            self,
            'Deus criou os números inteiros; todo o resto é obra do homem. Quem disse isso foi o matemático Leopold Kronecker.',
        )
        citacao.animar(self)
        self.wait(1.5)
        self.play(FadeOut(citacao))

        # 2. O relógio: os 60 minutos se acendem um a um.
        raio = conforme(2.2, 1.6)
        mostrador = Circle(radius=raio, color=TEXTO_SUAVE, stroke_width=4)
        marcas = VGroup()
        for i in range(60):
            angulo = PI / 2 - i * TAU / 60  # começa no 12 e anda no sentido horário
            direcao = np.array([np.cos(angulo), np.sin(angulo), 0])
            comprimento = 0.16 if i % 5 else 0.3
            marcas.add(
                Line(
                    (raio - comprimento) * direcao,
                    raio * direcao,
                    color=GRADE,
                    stroke_width=4 if i % 5 else 6,
                )
            )
        ponteiro_horas = Line(ORIGIN, 0.5 * raio * UP, color=TEXTO, stroke_width=7)
        ponteiro_minutos = Line(ORIGIN, 0.8 * raio * UP, color=TEXTO, stroke_width=5)
        ponteiro_horas.rotate(-TAU / 12 * 2, about_point=ORIGIN)  # duas horas
        relogio = VGroup(
            mostrador, marcas, ponteiro_horas, ponteiro_minutos, Dot(color=TEXTO)
        )

        frase = Text('uns 5 mil anos', font_size=conforme(40, 34), color=TEXTO)

        legenda(
            self,
            'Toda vez que você olha o relógio, tá usando uma ideia de uns 5 mil anos.',
        )
        self.play(
            Create(mostrador), FadeIn(ponteiro_horas, ponteiro_minutos, relogio[-1])
        )
        self.play(LaggedStart(*(Create(m) for m in marcas), lag_ratio=0.02, run_time=1))

        # O ValueTracker guarda quantos minutos já se acenderam. O updater de cada
        # marca lê o valor a cada quadro e pinta de DESTAQUE as que já passaram;
        # o ponteiro dos minutos gira junto, e o contador mostra o número.
        minutos = ValueTracker(0)
        for i, marca in enumerate(marcas):
            marca.add_updater(
                lambda m, i=i: m.set_color(
                    DESTAQUE if i < minutos.get_value() else GRADE
                )
            )
        ponteiro_minutos.add_updater(
            lambda p: p.become(
                Line(ORIGIN, 0.8 * raio * UP, color=TEXTO, stroke_width=5).rotate(
                    -minutos.get_value() * TAU / 60, about_point=ORIGIN
                )
            )
        )
        contador = Integer(0, font_size=conforme(56, 44), color=DESTAQUE)
        contador.add_updater(lambda c: c.set_value(int(minutos.get_value())))
        contador.next_to(mostrador, DOWN, buff=0.4)
        self.add(contador)
        legenda(self, 'Uma hora tem 60 minutos. E esse 60 vem de muito longe.')
        self.play(minutos.animate.set_value(60), run_time=4, rate_func=linear)
        for mob in (*marcas, ponteiro_minutos, contador):
            mob.clear_updaters()
        self.wait(0.5)

        frase.next_to(contador, DOWN, buff=0.3)
        self.play(FadeIn(frase, shift=0.2 * UP))
        self.wait(1)

        # 3. Linha do tempo: o 60 dos sumérios até as horas.
        topo = VGroup(relogio, contador, frase)
        self.play(
            topo.animate.scale(conforme(0.55, 0.5)).move_to(
                conforme(ponto(0, 0.45), ponto(0, 0.55))
            )
        )

        etapas = ['Sumérios', 'Babilônios', 'Astrônomos gregos', 'Horas']
        nos = VGroup(
            *(Text(e, font_size=conforme(30, 30), color=TEXTO) for e in etapas)
        )
        nos.arrange(lado_a_lado(), buff=conforme(1.0, 0.6))
        setas = VGroup(
            *(
                Arrow(
                    a.get_edge_center(lado_a_lado()),
                    b.get_edge_center(-lado_a_lado()),
                    buff=0.15,
                    color=PRIMARIA,
                )
                for a, b in zip(nos[:-1], nos[1:], strict=True)
            )
        )
        linha = VGroup(nos, setas)
        caber(linha, largura_max=0.9, altura_max=0.4)
        linha.next_to(topo, DOWN, buff=conforme(0.8, 0.6))
        nos[-1].set_color(DESTAQUE)

        legenda(
            self, 'Os sumérios, lá na antiga Mesopotâmia, contavam em grupos de 60.'
        )
        self.play(FadeIn(nos[0], shift=0.2 * UP))
        legenda(
            self,
            'Os babilônios herdaram esse costume, os astrônomos gregos usaram pra dividir o grau em minutos e segundos, e séculos depois a mesma divisão foi parar nas horas.',
        )
        for seta, no in zip(setas, nos[1:], strict=True):
            self.play(GrowArrow(seta), FadeIn(no, shift=0.2 * UP), run_time=0.8)
        self.wait(1.5)
        legenda(
            self,
            'Impérios caíram, línguas morreram, mas o 60 dos sumérios sobreviveu até o seu celular.',
        )
        self.play(FadeOut(topo), FadeOut(linha))

        # 4. As três coisas que todo mundo aprendeu cedo... e o "por quê?".
        tamanho = conforme(44, 34)
        fatos = VGroup(
            MathTex('2 + 3 = 3 + 2', font_size=tamanho * 1.2, color=TEXTO),
            Text('não se divide por zero', font_size=tamanho, color=TEXTO),
            Text('"menos com menos dá mais"', font_size=tamanho, color=TEXTO),
        ).arrange(DOWN, buff=0.6)
        caber(fatos, largura_max=0.85)
        fatos.move_to(ponto(0, 0.2))
        legenda(
            self,
            'Os números estão tão presentes no dia a dia que parece que sempre existiram. Você aprendeu cedo que 2 mais 3 é igual a 3 mais 2, que não se divide por zero, e que menos com menos dá mais.',
        )
        for fato in fatos:
            self.play(FadeIn(fato, shift=0.2 * UP))
            self.wait(0.5)

        pergunta = Text(
            'por quê?', font_size=conforme(96, 80), color=DESTAQUE, weight=BOLD
        )
        caber(pergunta, largura_max=0.8)
        pergunta.next_to(fatos, DOWN, buff=conforme(0.7, 0.9))
        legenda(self, 'Mas alguma vez alguém te explicou por quê?')
        self.play(fatos.animate.set_color(TEXTO_SUAVE), Write(pergunta))
        legenda(
            self,
            'Parece pergunta boba, mas não é. Muito erro em física, em cálculo ou no ENEM não tá no assunto difícil: é um sinal trocado, uma fração mal simplificada, uma desigualdade que devia ter virado e não virou.',
        )
        self.play(Indicate(pergunta, color=DESTAQUE, scale_factor=1.15))
        self.wait(1.5)
        self.play(FadeOut(fatos), FadeOut(pergunta))

        # 5. Título do vídeo.
        legenda(
            self,
            'Então hoje a gente volta pro começo de tudo: de onde vieram os números, como eles se organizam em conjuntos e quais são as poucas regras, os axiomas, de onde sai toda a aritmética. E no fim você vai conseguir provar que menos com menos dá mais.',
        )
        abertura(
            self,
            conforme(
                'Por que 2 + 3 é igual a 3 + 2?', 'Por que 2 + 3 é\nigual a 3 + 2?'
            ),
            conforme(
                'Os axiomas por trás da aritmética',
                'Os axiomas por trás\nda aritmética',
            ),
            pausa=2,
        )


def ovelha(cor_la=TEXTO, cor_cara=GRADE):
    """Ovelha estilizada: lã (círculos unidos numa forma só), cara, orelha e patas.

    Devolve VGroup(patas, la, orelha, cara) com cerca de 1 unidade de largura;
    redimensione com .scale(). A lã é um Union para o fade não mostrar as emendas.
    """
    centros = [(-0.3, 0), (-0.12, 0.08), (0.06, 0.08), (0.24, 0.02)]
    centros += [(-0.22, -0.12), (0, -0.1), (0.2, -0.12)]
    la = Union(
        *(Circle(radius=0.17).move_to([x, y, 0]) for x, y in centros),
        fill_color=cor_la,
        fill_opacity=1,
        stroke_width=0,
    )
    patas = VGroup(
        *(
            Line([x, -0.18, 0], [x, -0.42, 0], color=cor_cara, stroke_width=6)
            for x in (-0.28, -0.12, 0.12, 0.26)
        )
    )
    cara = Ellipse(width=0.24, height=0.32, fill_color=cor_cara, fill_opacity=1)
    cara.set_stroke(width=0).rotate(-PI / 8).move_to([0.43, 0.1, 0])
    orelha = Ellipse(width=0.16, height=0.07, fill_color=cor_cara, fill_opacity=1)
    orelha.set_stroke(width=0).rotate(PI / 10).move_to([0.37, 0.24, 0])
    return VGroup(patas, la, orelha, cara).move_to(ORIGIN)


def metade(o, lado):
    """Recorta a metade esquerda (lado=LEFT) ou direita (lado=RIGHT) de uma ovelha.

    Intersection com um retângulo que cobre só aquele lado; as patas não se
    recortam, ficam as que estão do lado escolhido.
    """
    patas, la, orelha, cara = o
    corte = Rectangle(width=o.width / 2 + 0.01, height=o.height * 1.2)
    corte.align_to(o, lado).match_y(o)
    meio = o.get_center()[0]
    pecas = VGroup()
    for forma in (la, orelha, cara):
        if (forma.get_center()[0] - meio) * lado[0] > -forma.width / 2:
            pecas.add(
                Intersection(
                    forma,
                    corte,
                    fill_color=forma.get_fill_color(),
                    fill_opacity=1,
                    stroke_width=0,
                )
            )
    pecas.add(*(p.copy() for p in patas if (p.get_x() - meio) * lado[0] > 0))
    return pecas


class Contar(Parte):
    def construct(self):
        titulo = Text('Contar', font_size=conforme(48, 44), color=DESTAQUE)
        encostar(titulo, UP)
        self.play(FadeIn(titulo, shift=0.2 * DOWN))

        # Rebanho: 6 ovelhas em uma linha (16:9) ou em duas fileiras de 3 (9:16),
        # cada uma com seu número embaixo, e a contagem "1, 2, 3, ..." abaixo de tudo.
        rebanho = VGroup(*(ovelha().scale(conforme(1.8, 1.2)) for _ in range(6)))
        rebanho.arrange_in_grid(rows=conforme(1, 2), buff=(conforme(0.5, 0.3), 1.0))
        caber(rebanho, largura_max=0.9, altura_max=0.45)
        numeros = VGroup()
        for i, o in enumerate(rebanho, start=1):
            n = MathTex(str(i), font_size=conforme(48, 40), color=PRIMARIA)
            numeros.add(n.next_to(o, DOWN, buff=0.15))
        contagem = MathTex(
            '1,\\ 2,\\ 3,\\ \\dots', font_size=conforme(72, 60), color=TEXTO
        )
        contagem.next_to(VGroup(rebanho, numeros), DOWN, buff=conforme(0.9, 1.1))
        VGroup(rebanho, numeros, contagem).move_to(ponto(0, -0.05))

        legenda(
            self,
            'Os primeiros números nasceram de uma necessidade bem prática: contar. Quantas ovelhas tem o rebanho? Quantos dias faltam pra próxima cheia do rio?',
        )
        for i, (o, n) in enumerate(zip(rebanho, numeros, strict=True)):
            self.play(
                FadeIn(o, shift=0.3 * RIGHT),
                FadeIn(n, shift=0.2 * UP),
                run_time=0.9 if i < 2 else 0.6,
            )
        self.wait(0.5)
        legenda(self, 'Pra isso bastam os números 1, 2, 3, e assim por diante.')
        self.play(
            TransformFromCopy(numeros[:3], contagem[0][:5]), FadeIn(contagem[0][5:])
        )
        self.wait(1.5)
        self.play(FadeOut(rebanho), FadeOut(numeros), FadeOut(contagem))

        # O que não serve para contar ovelhas: -7 ovelhas e meia ovelha.
        tamanho = conforme(44, 36)
        negativas = VGroup(
            MathTex('-7', font_size=tamanho * 1.2, color=TEXTO),
            Text('ovelhas', font_size=tamanho, color=TEXTO),
        ).arrange(RIGHT, buff=0.2)

        inteira = ovelha().scale(conforme(2.2, 1.8))
        esquerda, direita = metade(inteira, LEFT), metade(inteira, RIGHT)
        meia_texto = Text('meia ovelha', font_size=tamanho, color=TEXTO)
        meia = VGroup(VGroup(esquerda, direita), meia_texto).arrange(DOWN, buff=0.35)

        exemplos = VGroup(negativas, meia).arrange(
            lado_a_lado(), buff=conforme(2.0, 1.4)
        )
        caber(exemplos, largura_max=0.85, altura_max=0.6)
        exemplos.move_to(ponto(0, -0.05))

        def riscar(alvo):
            return Create(
                Cross(alvo, stroke_color=ERRO, stroke_width=8, scale_factor=1.1)
            )

        legenda(self, 'Ninguém precisa de menos 7 ovelhas...')
        self.play(FadeIn(negativas, shift=0.2 * UP))
        self.wait(0.5)
        self.play(riscar(negativas))
        self.wait(0.5)

        # A ovelha entra inteira e se parte ao meio; a metade esquerda vai embora.
        legenda(self, '...nem de meia ovelha. Pelo menos não viva.')
        self.play(FadeIn(esquerda), FadeIn(direita))
        self.play(
            esquerda.animate.shift(0.4 * LEFT),
            direita.animate.shift(0.4 * RIGHT),
        )
        self.play(
            FadeOut(esquerda, shift=0.3 * LEFT),
            direita.animate.set_x(meia_texto.get_x()),
            FadeIn(meia_texto, shift=0.2 * UP),
        )
        self.play(riscar(VGroup(direita, meia_texto)))
        self.wait(1.5)
        self.play(*(FadeOut(m) for m in self.mobjects))


# ---------------------------------------------------------------------------
# Peças usadas em várias cenas
# ---------------------------------------------------------------------------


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
        cena.play(*(FadeOut(m) for m in cena.mobjects))


# ---------------------------------------------------------------------------
# Os babilônios e o valor da posição
# ---------------------------------------------------------------------------


def cunha(color=TEXTO):
    """Marca em forma de cunha, como a escrita cuneiforme (só decorativa)."""
    cabeca = Polygon([-0.1, 0.22, 0], [0.1, 0.22, 0], [0, 0.08, 0])
    corpo = Polygon([-0.03, 0.12, 0], [0.03, 0.12, 0], [0, -0.22, 0])
    return VGroup(cabeca, corpo).set_fill(color, 1).set_stroke(width=0)


class SistemaPosicional(Parte):
    def construct(self):
        cab = cabecalho('Os babilônios e o valor da posição')
        data = nota('por volta de 2000 a.C.').next_to(cab, DOWN, buff=0.25)
        legenda(
            self,
            'Os sumérios já usavam grupos de 60 lá por 3000 antes de Cristo. Mas o salto de verdade veio com os babilônios, por volta de 2000 antes de Cristo.',
        )
        self.play(FadeIn(cab, shift=0.2 * DOWN), FadeIn(data))

        rotulo = Text('sistema posicional', font_size=conforme(48, 36), color=PRIMARIA)
        rotulo.move_to(ponto(0, 0.1))
        legenda(self, 'Eles criaram o primeiro sistema posicional que se conhece.')
        self.play(Write(rotulo))
        self.wait(1)
        self.play(FadeOut(rotulo), FadeOut(data))

        # 222: o mesmo símbolo vale duzentos, vinte e dois conforme a posição.
        cores = [PRIMARIA, SECUNDARIA, TERCIARIA]
        numero = MathTex('2', '2', '2', font_size=conforme(160, 130))
        numero.move_to(ponto(0, conforme(0.35, 0.3)))
        palavras = VGroup(
            *(
                Text(p, font_size=conforme(40, 30), color=c)
                for p, c in zip(['duzentos', 'vinte', 'dois'], cores, strict=True)
            )
        ).arrange(RIGHT, buff=conforme(1.2, 0.35))
        caber(palavras, largura_max=0.9)
        palavras.next_to(numero, DOWN, buff=conforme(1.4, 1.2))
        setas = VGroup(
            *(
                Arrow(d.get_bottom(), p.get_top(), buff=0.15, color=c, stroke_width=5)
                for d, p, c in zip(numero, palavras, cores, strict=True)
            )
        )
        frase = linhas(
            conforme(
                'mesmo símbolo, três valores diferentes',
                'mesmo símbolo,\ntrês valores diferentes',
            ),
            conforme(36, 30),
        )
        frase.next_to(palavras, DOWN, buff=conforme(0.8, 0.9))
        VGroup(numero, palavras, setas, frase).move_to(ponto(0, -0.05))

        legenda(
            self,
            'E o que isso quer dizer? Que o valor de um símbolo depende da posição em que ele aparece. A gente faz igualzinho no nosso sistema decimal.',
        )
        self.play(Write(numero))
        legenda(
            self,
            'No 222, o primeiro 2 vale duzentos, o segundo vale vinte e o último vale dois.',
        )
        for d, s, p, c in zip(numero, setas, palavras, cores, strict=True):
            self.play(d.animate.set_color(c), GrowArrow(s), FadeIn(p, shift=0.2 * DOWN))
        legenda(self, 'Mesmo símbolo, três valores diferentes.')
        self.play(FadeIn(frase, shift=0.2 * UP))
        self.wait(1.5)
        self.play(FadeOut(VGroup(numero, palavras, setas, frase)))

        # Base 60: três casas; a do meio está vazia e vira só um espaço.
        base = Text('base 60', font_size=conforme(48, 40), color=PRIMARIA)
        casas = VGroup(*(Square(1.4, color=GRADE, stroke_width=4) for _ in range(3)))
        casas.arrange(RIGHT, buff=0.25)
        caber(casas, largura_max=0.9)
        casas.move_to(ponto(0, 0))
        base.next_to(casas, UP, buff=conforme(0.9, 0.8))
        fator = casas[0].width / 1.4
        marcas = VGroup(
            VGroup(cunha(), cunha()).arrange(RIGHT, buff=0.08),
            VGroup(cunha(), cunha(), cunha()).arrange(RIGHT, buff=0.08),
        )
        for m, casa in zip(marcas, (casas[0], casas[2]), strict=True):
            m.scale(1.6 * fator).move_to(casa)

        legenda(self, 'Os babilônios faziam isso em base 60.')
        self.play(FadeIn(base, shift=0.2 * DOWN))
        self.play(Create(casas), FadeIn(marcas))
        self.wait(0.5)

        espaco = nota('um espaço', color=ALERTA).next_to(casas[1], DOWN, buff=0.3)
        legenda(
            self,
            'Só que, por muito tempo, eles não tiveram um símbolo pro zero. Quando uma posição ficava vazia, deixavam um espaço...',
        )
        self.play(casas[1].animate.set_stroke(ALERTA), FadeIn(espaco))
        interrogacao = Text('?', font_size=conforme(80, 64), color=ALERTA)
        interrogacao.move_to(casas[1])
        contexto = nota(
            conforme(
                'quem lia precisava adivinhar pelo contexto',
                'quem lia precisava\nadivinhar pelo contexto',
            )
        ).next_to(espaco, DOWN, buff=0.4)
        legenda(self, '...e quem lesse que adivinhasse pelo contexto.')
        self.play(FadeIn(interrogacao, scale=1.5), FadeIn(contexto))
        self.wait(1.5)

        # Bem mais tarde: um sinal para marcar a posição vazia (duas cunhas inclinadas).
        sinal = VGroup(cunha(DESTAQUE), cunha(DESTAQUE)).arrange(DOWN, buff=-0.05)
        sinal.rotate(-PI / 5).scale(1.6 * fator).move_to(casas[1])
        descricao = nota(
            conforme(
                'um sinal para marcar a posição vazia',
                'um sinal para marcar\na posição vazia',
            ),
            color=DESTAQUE,
        ).move_to(VGroup(espaco, contexto))
        legenda(
            self,
            'Só bem mais tarde eles passaram a usar um sinal pra marcar a posição vazia.',
        )
        self.play(
            FadeOut(interrogacao),
            FadeIn(sinal, scale=0.5),
            casas[1].animate.set_stroke(DESTAQUE),
            FadeOut(espaco),
            ReplacementTransform(contexto, descricao),
        )
        self.wait(2)
        limpar(self)


# ---------------------------------------------------------------------------
# Os egípcios e as pirâmides
# ---------------------------------------------------------------------------


def traco(color=TEXTO):
    """Hieróglifo do 1: um traço vertical."""
    return Line(0.3 * DOWN, 0.3 * UP, color=color, stroke_width=7)


def arco(color=TEXTO):
    """Hieróglifo do 10: uma espécie de arco (U invertido)."""
    return VGroup(
        Line([-0.18, -0.3, 0], [-0.18, 0.05, 0]),
        Arc(radius=0.18, start_angle=0, angle=PI, arc_center=[0, 0.05, 0]),
        Line([0.18, 0.05, 0], [0.18, -0.3, 0]),
    ).set_stroke(color, 7)


def corda(color=TEXTO):
    """Hieróglifo do 100: uma corda enrolada (espiral com uma ponta solta)."""

    def r(t):
        return 0.03 + 0.025 * t

    espiral = ParametricFunction(
        lambda t: np.array([r(t) * np.cos(t), r(t) * np.sin(t), 0]),
        t_range=[0, 3 * TAU - PI / 2],
    )
    ponta = Line(espiral.get_end(), espiral.get_end() + 0.3 * DOWN)
    return VGroup(espiral, ponta).set_stroke(color, 6).move_to(ORIGIN)


def pessoa(color=TEXTO_SUAVE):
    cabeca = Circle(radius=0.12, fill_color=color, fill_opacity=1, stroke_width=0)
    corpo = RoundedRectangle(width=0.32, height=0.38, corner_radius=0.12)
    corpo.set_fill(color, 1).set_stroke(width=0).next_to(cabeca, DOWN, buff=0.04)
    return VGroup(cabeca, corpo)


class EgipciosEPiramides(Parte):
    def construct(self):
        cab = cabecalho('Os egípcios e as pirâmides')
        legenda(
            self,
            'Os egípcios contavam em base 10, mas o sistema deles não era posicional: era aditivo.',
        )
        self.play(FadeIn(cab, shift=0.2 * DOWN))

        rotulos = VGroup(
            Text('base 10', font_size=conforme(40, 34), color=PRIMARIA),
            Text('aditivo', font_size=conforme(40, 34), color=SECUNDARIA),
        ).arrange(RIGHT, buff=1.0)
        rotulos.next_to(cab, DOWN, buff=0.4)
        self.play(FadeIn(rotulos[0]))
        self.play(FadeIn(rotulos[1]))

        # Os três hieróglifos e seus valores.
        escala = conforme(1.6, 1.4)
        colunas = VGroup()
        for f, v, n in (
            (traco, '1', 'traço'),
            (arco, '10', 'arco'),
            (corda, '100', 'corda\nenrolada'),
        ):
            simbolo = f().scale(escala)
            valor = MathTex(v, font_size=conforme(48, 40))
            colunas.add(VGroup(simbolo, valor, nota(n)))
        # Símbolos com a base na mesma linha; valores e nomes alinhados embaixo.
        for i, c in enumerate(colunas):
            x = (i - 1) * conforme(3.0, 1.5)
            c[0].move_to([x, 0, 0], aligned_edge=DOWN)
            c[1].move_to([x, -0.5, 0])
            c[2].next_to(c[1], DOWN, buff=0.25)
        caber(colunas, largura_max=0.9)
        colunas.move_to(ponto(0, -0.05))
        legenda(
            self,
            'Tinha um hieróglifo pro 1, que era um traço, outro pro 10, uma espécie de arco, outro pro 100, uma corda enrolada, e assim por diante.',
        )
        for c in colunas:
            self.play(Create(c[0]), FadeIn(c[1]), FadeIn(c[2]), run_time=0.8)
        self.wait(1)
        self.play(FadeOut(colunas))

        # 23 = dois arcos e três traços; embaralhar não muda o número.
        vinte_tres = VGroup(arco(), arco(), traco(), traco(), traco()).scale(escala)
        vinte_tres.arrange(RIGHT, buff=0.35).move_to(ponto(0, 0.1))
        rotulo23 = MathTex('23', font_size=conforme(72, 60), color=DESTAQUE)
        rotulo23.next_to(vinte_tres, DOWN, buff=0.6)
        legenda(self, 'Pra escrever 23, eles desenhavam dois arcos e três traços.')
        self.play(LaggedStart(*(Create(s) for s in vinte_tres), lag_ratio=0.3))
        self.play(FadeIn(rotulo23))
        # Nova ordem (traço, arco, traço, arco, traço). Os destinos vêm de cópias
        # reorganizadas com arrange, porque arco e traço têm larguras diferentes.
        nova_ordem = [vinte_tres[i] for i in (2, 0, 3, 1, 4)]
        alvos = VGroup(*(s.copy() for s in nova_ordem))
        alvos.arrange(RIGHT, buff=0.35).move_to(vinte_tres)
        legenda(self, 'E a ordem não importava: embaralhou, continua sendo 23.')
        self.play(
            *(s.animate.move_to(a) for s, a in zip(nova_ordem, alvos, strict=True)),
            path_arc=PI / 2,
            run_time=1.5,
        )
        ordem = nota('a ordem não importa').next_to(rotulo23, DOWN, buff=0.4)
        self.play(Indicate(rotulo23), FadeIn(ordem))
        self.wait(1)
        self.play(FadeOut(VGroup(vinte_tres, rotulo23, ordem, rotulos)))

        # 999 exigia 27 símbolos: nove de cada.
        nove = VGroup(*(f().scale(0.8) for f in [corda] * 9 + [arco] * 9 + [traco] * 9))
        nove.arrange_in_grid(rows=3, buff=(0.25, 0.4))
        caber(nove, largura_max=0.85, altura_max=0.4)
        rotulo999 = MathTex('999', font_size=conforme(72, 60), color=DESTAQUE)
        contagem = Text('27 símbolos', font_size=conforme(40, 32), color=ALERTA)
        bloco = VGroup(rotulo999, nove, contagem).arrange(DOWN, buff=0.5)
        bloco.move_to(ponto(0, -0.05))
        legenda(
            self, 'Funcionava, mas olha o trabalho: pra escrever 999 eram 27 símbolos.'
        )
        self.play(FadeIn(rotulo999))
        self.play(
            LaggedStart(
                *(FadeIn(s, scale=0.5) for s in nove), lag_ratio=0.05, run_time=2
            )
        )
        self.play(FadeIn(contagem, shift=0.2 * UP))
        self.wait(1.5)
        self.play(FadeOut(bloco))

        # Unidades de comprimento e o seked da Grande Pirâmide.
        unidades = VGroup(
            Text('côvado real = 7 palmos', font_size=conforme(36, 28)),
            Text('palmo = 4 dedos', font_size=conforme(36, 28)),
        ).arrange(DOWN, buff=0.25)
        unidades.next_to(cab, DOWN, buff=0.4)
        legenda(
            self,
            'Pra construir as pirâmides, eles usavam unidades de comprimento. O côvado real era dividido em 7 palmos, e cada palmo em 4 dedos.',
        )
        self.play(FadeIn(unidades, shift=0.2 * DOWN))

        # Face da pirâmide: 1 côvado (7 palmos) de altura para 5 palmos e 2 dedos
        # (5,5 palmos) na horizontal. O triângulo usa exatamente essa proporção.
        # Monta tudo na origem e depois encaixa o conjunto (com os rótulos) no quadro.
        h = 3.4
        meia_base = h * 5.5 / 7
        topo, centro, canto = h * UP, ORIGIN, meia_base * RIGHT
        piramide = Polygon(
            meia_base * LEFT, canto, topo, color=ALERTA, fill_opacity=0.15
        )
        altura = DashedLine(topo, centro, color=TEXTO_SUAVE)
        base_dir = Line(centro, canto, color=PRIMARIA, stroke_width=6)
        txt_altura = Text('1 côvado', font_size=30)
        txt_altura.next_to(altura, LEFT, buff=0.15)
        txt_base = Text('5 palmos e 2 dedos', font_size=30, color=PRIMARIA)
        txt_base.next_to(base_dir, DOWN, buff=0.2)
        seked = nota('seked', font_size=30, color=PRIMARIA)
        seked.next_to(txt_base, DOWN, buff=0.15)
        angulo = Angle(
            Line(canto, topo), Line(canto, centro), radius=0.6, color=DESTAQUE
        )
        valor = MathTex('51{,}8^\\circ', font_size=40, color=DESTAQUE)
        valor.next_to(angulo, LEFT, buff=0.08).shift(0.2 * UP)
        desenho = VGroup(piramide, altura, base_dir)
        tudo = VGroup(desenho, txt_altura, txt_base, seked, angulo, valor)
        no_espaco(tudo, unidades, buff=0.5)

        legenda(
            self,
            'A inclinação de uma pirâmide era medida pelo seked: quantos palmos a face avança na horizontal a cada côvado de altura.',
        )
        self.play(Create(piramide))
        self.play(Create(altura), FadeIn(txt_altura))
        legenda(self, 'A Grande Pirâmide de Gizé tem um seked de 5 palmos e 2 dedos...')
        self.play(Create(base_dir), FadeIn(txt_base), FadeIn(seked))
        legenda(self, '...o que dá uma inclinação de mais ou menos 51,8 graus.')
        self.play(Create(angulo), Write(valor))
        self.wait(2)
        self.play(
            FadeOut(
                VGroup(unidades, desenho, txt_altura, txt_base, seked, angulo, valor)
            )
        )

        # Papiro de Rhind: repartir pães entre dez homens faz surgir as frações.
        papiro = VGroup(
            Text('Papiro de Rhind', font_size=conforme(40, 34)),
            nota(
                conforme(
                    'copiado pelo escriba Ahmes há uns 3.600 anos',
                    'copiado pelo escriba Ahmes\nhá uns 3.600 anos',
                )
            ),
        ).arrange(DOWN, buff=0.2)
        caber(papiro, largura_max=0.9)
        papiro.next_to(cab, DOWN, buff=0.4)
        legenda(
            self,
            'O Papiro de Rhind, copiado pelo escriba Ahmes há uns 3.600 anos, traz problemas de seked...',
        )
        self.play(FadeIn(papiro, shift=0.2 * DOWN))

        homens = VGroup(*(pessoa() for _ in range(10)))
        homens.arrange_in_grid(rows=conforme(1, 2), buff=(0.35, 0.7))
        caber(homens, largura_max=0.85)
        encostar(homens, DOWN, fracao_margem=0.1)
        # O pão (e depois a fração) fica no meio do espaço entre o papiro e os homens,
        # descontando a altura que as fatias vão ocupar em cima de cada homem.
        pao = RoundedRectangle(width=conforme(5, 3.6), height=0.9, corner_radius=0.4)
        meio = (papiro.get_bottom()[1] + homens.get_top()[1] + 0.5) / 2
        pao.set_fill(ALERTA, 1).set_stroke(width=0).move_to([0, meio, 0])

        legenda(
            self, '...e também problemas como repartir alguns pães entre dez homens.'
        )
        self.play(FadeIn(homens, lag_ratio=0.1), FadeIn(pao))
        # O pão vira 10 fatias (recortes do próprio pão) e cada uma vai para um homem.
        largura_fatia = pao.width / 10
        fatias = VGroup(
            *(
                Intersection(
                    pao,
                    Rectangle(width=largura_fatia, height=2).move_to(
                        pao.get_left() + (i + 0.5) * largura_fatia * RIGHT
                    ),
                    fill_color=ALERTA,
                    fill_opacity=1,
                    stroke_width=0,
                )
                for i in range(10)
            )
        )
        self.remove(pao)
        self.add(fatias)
        legenda(self, 'E repartir pão não dá pra fazer só com números inteiros...')
        self.play(fatias.animate.arrange(RIGHT, buff=0.1).move_to(pao))
        self.play(
            LaggedStart(
                *(
                    f.animate.scale(0.6).next_to(homem, UP, buff=0.1)
                    for f, homem in zip(fatias, homens, strict=True)
                ),
                lag_ratio=0.1,
                run_time=2,
            )
        )
        fracao = MathTex('\\frac{1}{10}', font_size=conforme(96, 80), color=DESTAQUE)
        rotulo = Text('frações', font_size=conforme(44, 36), color=DESTAQUE)
        VGroup(fracao, rotulo).arrange(RIGHT, buff=0.5).move_to([0, meio, 0])
        legenda(self, '...aí aparecem as frações.')
        self.play(Write(fracao), FadeIn(rotulo))
        self.wait(2)
        limpar(self)


# ---------------------------------------------------------------------------
# Zero, dívidas e números negativos
# ---------------------------------------------------------------------------


def varetas(cor, contorno, n=4):
    """Varetas de contar chinesas."""
    return VGroup(
        *(
            RoundedRectangle(width=0.12, height=1.3, corner_radius=0.05)
            .set_fill(cor, 1)
            .set_stroke(contorno, 2)
            for _ in range(n)
        )
    ).arrange(RIGHT, buff=0.12)


class NegativosEZero(Parte):
    def construct(self):
        cab = cabecalho('Zero, dívidas e números negativos')
        legenda(self, 'Os números negativos demoraram muito pra serem aceitos.')
        self.play(FadeIn(cab, shift=0.2 * DOWN))

        # China: varetas vermelhas (positivas) e pretas (negativas).
        # As pretas têm contorno claro para aparecer no fundo escuro.
        china = VGroup(
            Text('China', font_size=conforme(40, 34)), nota('há uns 2 mil anos')
        )
        china.arrange(DOWN, buff=0.15).next_to(cab, DOWN, buff=0.4)
        vermelhas = VGroup(varetas(ERRO, ERRO), nota('positivas', color=ERRO))
        pretas = VGroup(varetas(FUNDO, TEXTO_SUAVE), nota('negativas'))
        for grupo in (vermelhas, pretas):
            grupo.arrange(DOWN, buff=0.3)
        conjunto = VGroup(vermelhas, pretas).arrange(RIGHT, buff=conforme(2.0, 0.8))
        conjunto.move_to(ponto(0, -0.1))
        legenda(
            self,
            'Na China, há uns 2 mil anos, os matemáticos já faziam conta com varetas...',
        )
        self.play(FadeIn(china))
        legenda(
            self, '...vermelhas pras quantidades positivas e pretas pras negativas.'
        )
        self.play(
            LaggedStart(
                FadeIn(vermelhas, shift=0.2 * UP),
                FadeIn(pretas, shift=0.2 * UP),
                lag_ratio=0.4,
            )
        )
        self.wait(1.5)
        self.play(FadeOut(china), FadeOut(conjunto))

        # Índia, 628: Brahmagupta, o zero, fortunas e dívidas.
        india = VGroup(
            Text('Índia, 628', font_size=conforme(40, 34)),
            Text('Brahmagupta', font_size=conforme(40, 34), color=PRIMARIA),
            nota('Brahmasphutasiddhanta', slant=ITALIC),
        ).arrange(DOWN, buff=0.15)
        caber(india, largura_max=0.9)
        india.next_to(cab, DOWN, buff=0.4)
        zero = VGroup(
            MathTex('0', font_size=conforme(120, 100), color=DESTAQUE),
            nota('o zero como um número\nde verdade'),
        ).arrange(DOWN, buff=0.25)
        zero.move_to(ponto(0, -0.2))
        legenda(
            self,
            'Na Índia, em 628, o matemático Brahmagupta escreveu o Brahmasphutasiddhanta.',
        )
        self.play(FadeIn(india))
        legenda(
            self,
            'Foi o primeiro livro conhecido a tratar o zero como um número de verdade, com regras pra fazer conta com ele e com os negativos.',
        )
        self.play(FadeIn(zero, scale=0.8))
        self.wait(1.2)
        self.play(FadeOut(zero))

        colunas = VGroup(
            VGroup(
                Text('fortunas', font_size=conforme(44, 34), color=SECUNDARIA),
                nota('positivos'),
            ).arrange(DOWN, buff=0.2),
            VGroup(
                Text('dívidas', font_size=conforme(44, 34), color=ERRO),
                nota('negativos'),
            ).arrange(DOWN, buff=0.2),
        ).arrange(RIGHT, buff=conforme(2.5, 0.7))
        caber(colunas, largura_max=0.85)
        colunas.move_to(ponto(0, -0.1))
        regra = linhas(
            conforme(
                'dívida vezes dívida dá fortuna', 'dívida vezes dívida\ndá fortuna'
            ),
            conforme(44, 34),
            DESTAQUE,
        )
        caber(regra, largura_max=0.85)
        regra.next_to(colunas, DOWN, buff=conforme(0.8, 0.9))
        moldura = SurroundingRectangle(
            regra, color=DESTAQUE, buff=0.25, corner_radius=0.1
        )
        legenda(
            self,
            'Brahmagupta chamava os positivos de fortunas e os negativos de dívidas.',
        )
        self.play(FadeIn(colunas[0], shift=0.2 * UP))
        self.play(FadeIn(colunas[1], shift=0.2 * UP))
        legenda(
            self,
            'E uma das regras dele dizia que dívida vezes dívida dá fortuna. Guarda isso, que a gente vai provar essa regra mais pra frente.',
        )
        self.play(Write(regra))
        self.play(Create(moldura))
        self.wait(2)
        self.play(FadeOut(VGroup(india, colunas, regra, moldura)))

        # Europa, 1544: Michael Stifel e os "números absurdos".
        europa = VGroup(
            Text('Europa, 1544', font_size=conforme(40, 34)),
            Text('Michael Stifel', font_size=conforme(40, 34), color=PRIMARIA),
        ).arrange(DOWN, buff=0.15)
        europa.next_to(cab, DOWN, buff=0.4)
        absurdi = VGroup(
            Text('numeri absurdi', font_size=conforme(60, 44), slant=ITALIC),
            nota('"números absurdos"'),
        ).arrange(DOWN, buff=0.3)
        caber(absurdi, largura_max=0.85)
        absurdi.move_to(ponto(0, -0.05))
        legenda(
            self,
            'Já na Europa, a resistência durou séculos. Em 1544, o alemão Michael Stifel ainda chamava os negativos de numeri absurdi, números absurdos.',
        )
        self.play(FadeIn(europa))
        self.play(Write(absurdi[0]), FadeIn(absurdi[1]))
        self.wait(1.2)
        legenda(
            self,
            'Hoje eles aparecem no extrato do banco e na previsão do tempo, e ninguém acha absurdo.',
        )
        self.play(riscar(absurdi))
        self.wait(1.5)
        limpar(self)


# ---------------------------------------------------------------------------
# A diagonal do quadrado
# ---------------------------------------------------------------------------


class DiagonalDoQuadrado(Parte):
    def construct(self):
        cab = cabecalho('A diagonal do quadrado')
        legenda(self, 'Por último, os gregos.')
        self.play(FadeIn(cab, shift=0.2 * DOWN))

        crenca = VGroup(
            Text('pitagóricos', font_size=conforme(40, 34), color=PRIMARIA),
            nota(
                conforme(
                    'tudo descrito por razões entre números inteiros',
                    'tudo descrito por razões\nentre números inteiros',
                )
            ),
        ).arrange(DOWN, buff=0.2)
        caber(crenca, largura_max=0.9)
        crenca.next_to(cab, DOWN, buff=0.4)
        legenda(
            self,
            'Os pitagóricos acreditavam que tudo no universo podia ser descrito por razões entre números inteiros.',
        )
        self.play(FadeIn(crenca))

        lado = conforme(2.8, 2.6)
        quadrado = Square(lado, color=TEXTO, stroke_width=5)
        quadrado.move_to(ponto(0, conforme(-0.2, -0.05)))
        um_baixo = MathTex('1', font_size=conforme(48, 40)).next_to(
            quadrado, DOWN, buff=0.2
        )
        um_esq = MathTex('1', font_size=conforme(48, 40)).next_to(
            quadrado, LEFT, buff=0.2
        )
        diagonal = Line(
            quadrado.get_corner(DL),
            quadrado.get_corner(UR),
            color=DESTAQUE,
            stroke_width=7,
        )
        raiz = MathTex('\\sqrt{2}', font_size=conforme(56, 48), color=DESTAQUE)
        raiz.move_to(diagonal.get_center() + 0.45 * normalize(UL))

        nao = linhas('não pode ser escrita\ncomo uma fração', conforme(36, 30), ERRO)
        nao.next_to(quadrado, conforme(RIGHT, DOWN), buff=conforme(0.8, 0.9))
        # Centraliza o desenho junto com a frase que vai aparecer ao lado (ou embaixo).
        figura = VGroup(quadrado, um_baixo, um_esq, diagonal, raiz, nao)
        no_espaco(figura, crenca)

        legenda(
            self, 'Até que alguém percebeu que a diagonal de um quadrado de lado 1...'
        )
        self.play(Create(quadrado), FadeIn(um_baixo), FadeIn(um_esq))
        self.play(Create(diagonal))
        legenda(self, '...que mede raiz de 2...')
        self.play(Write(raiz))
        self.wait(0.5)
        legenda(self, '...não pode ser escrita como uma fração.')
        self.play(FadeIn(nao, shift=0.2 * UP))
        legenda(
            self,
            'Diz a lenda que Hipaso de Metaponto, o pitagórico que teria revelado isso, foi jogado ao mar. Os historiadores duvidam bastante dessa história, mas o choque foi real: existiam números que não eram frações.',
        )
        self.wait(2)
        self.play(
            FadeOut(VGroup(crenca, quadrado, um_baixo, um_esq, diagonal, raiz, nao))
        )

        # O padrão: cada necessidade nova ampliou o que entendíamos por "número".
        pares = [
            ('contar', 'naturais'),
            ('dívidas e temperaturas\nabaixo de zero', 'negativos'),
            ('repartir', 'frações'),
            ('a diagonal\ndo quadrado', 'números que não\nsão frações'),
        ]
        cores = [PRIMARIA, SECUNDARIA, ALERTA, TERCIARIA]
        # 16:9: causa -> efeito em linhas, com as setas alinhadas numa coluna.
        # 9:16: cada par vira um bloco causa / seta para baixo / efeito.
        tamanho = conforme(34, 28)
        tabela = VGroup()
        for i, ((causa, efeito), cor) in enumerate(zip(pares, cores, strict=True)):
            esquerda = linhas(causa, tamanho)
            direita = linhas(efeito, tamanho, cor)
            if vertical():
                seta = Arrow(UP, DOWN, color=cor, buff=0).scale(0.25)
                tabela.add(VGroup(esquerda, seta, direita).arrange(DOWN, buff=0.12))
            else:
                seta = Arrow(LEFT, RIGHT, color=cor, buff=0).scale(0.5)
                seta.move_to(i * 1.15 * DOWN)
                esquerda.next_to(seta, LEFT, buff=0.25)
                direita.next_to(seta, RIGHT, buff=0.25)
                tabela.add(VGroup(esquerda, seta, direita))
        if vertical():
            tabela.arrange(DOWN, buff=0.4)
        no_espaco(tabela, cab, largura_max=0.95)

        legenda(
            self,
            'Repara no padrão: contar deu origem aos naturais. Dívidas e temperaturas abaixo de zero, aos negativos. Repartir, às frações. E a diagonal do quadrado, a números que não são frações. Cada necessidade nova ampliou o que a gente entendia por número, e é essa ampliação que os conjuntos numéricos organizam.',
        )
        for linha in tabela:
            self.play(
                FadeIn(linha[0]),
                GrowArrow(linha[1]),
                FadeIn(linha[2], shift=0.2 * RIGHT),
            )
            self.wait(0.4)
        self.wait(2)
        limpar(self)


# ---------------------------------------------------------------------------
# Conjuntos numéricos
# ---------------------------------------------------------------------------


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


class PertenceEContido(Parte):
    def construct(self):
        cab = cabecalho('Conjuntos numéricos')
        legenda(self, 'Então vamos aos conjuntos numéricos.')
        self.play(FadeIn(cab, shift=0.2 * DOWN))

        # Um conjunto como uma região, com seus elementos (pontos) dentro.
        regiao = Ellipse(width=3.2, height=2.2, color=PRIMARIA, fill_opacity=0.1)
        nome = formula('A', color=PRIMARIA).next_to(regiao, UL, buff=-0.2)
        pontos = VGroup(
            *(
                Dot(regiao.get_center() + np.array([x, y, 0]), color=TEXTO)
                for x, y in [
                    (-0.8, 0.3),
                    (-0.2, -0.5),
                    (0.4, 0.4),
                    (0.9, -0.2),
                    (0.1, 0.1),
                ]
            )
        )
        conjunto = VGroup(regiao, nome, pontos)
        defin = VGroup(
            linhas('conjunto', conforme(40, 34), PRIMARIA),
            nota('uma coleção de objetos'),
            linhas('elementos', conforme(40, 34), TEXTO),
            nota('os objetos do conjunto'),
        ).arrange(DOWN, buff=0.2)
        defin[2].shift(0.2 * DOWN)
        defin[3].shift(0.2 * DOWN)
        tela = VGroup(conjunto, defin).arrange(lado_a_lado(), buff=conforme(1.5, 0.6))
        no_espaco(tela, cab)

        legenda(self, 'Um conjunto é uma coleção de objetos...')
        self.play(DrawBorderThenFill(regiao), FadeIn(nome), FadeIn(defin[:2]))
        legenda(self, '...e esses objetos...')
        self.play(LaggedStart(*(GrowFromCenter(p) for p in pontos), lag_ratio=0.15))
        legenda(
            self,
            '...a gente chama de elementos. Um conjunto numérico é uma coleção de números reunidos por uma característica em comum.',
        )
        self.play(FadeIn(defin[2:]), Indicate(pontos, color=DESTAQUE))
        self.wait(1)

        # a ∈ A: um ponto de fora entra na região.
        a = VGroup(Dot(color=DESTAQUE), formula('a', color=DESTAQUE))
        a[1].scale(0.8).next_to(a[0], UR, buff=0.05)
        a.move_to(regiao.get_right() + 1.0 * RIGHT + 0.6 * UP)
        pertence = VGroup(
            formula('a \\in A'),
            nota('"a pertence a A"'),
            formula('3 \\in \\mathbb{N}', color=PRIMARIA),
        ).arrange(DOWN, buff=0.35)
        pertence.move_to(defin)
        legenda(self, 'Agora, dois símbolos que vão aparecer o tempo todo.')
        self.play(FadeOut(defin), FadeIn(a))
        legenda(self, 'Quando o número a é um elemento do conjunto A...')
        self.play(
            a.animate.move_to(regiao.get_center() + 0.5 * RIGHT + 0.1 * DOWN),
            run_time=1.2,
        )
        legenda(self, '...a gente escreve assim e lê: a pertence a A.')
        self.play(Write(pertence[0]), FadeIn(pertence[1]))
        self.wait(0.5)
        legenda(self, 'Por exemplo, 3 pertence aos naturais.')
        self.play(FadeIn(pertence[2], shift=0.2 * UP))
        self.wait(1.5)

        # A ⊂ B: a região A inteira cabe dentro de uma região maior B.
        # B do mesmo tamanho que A tinha; A encolhe para caber dentro dele.
        grande = Ellipse(
            width=regiao.width,
            height=regiao.height,
            color=SECUNDARIA,
            fill_opacity=0.08,
        )
        grande.move_to(regiao)
        nome_b = formula('B', color=SECUNDARIA).next_to(grande, UL, buff=-0.25)
        contido = VGroup(
            formula('A \\subset B'),
            nota('"A está contido em B"'),
            nota('todo elemento de A\ntambém é elemento de B', color=TEXTO),
        ).arrange(DOWN, buff=0.35)
        contido.move_to(pertence)
        menor = VGroup(regiao, nome, pontos, a)
        legenda(self, 'O outro símbolo compara dois conjuntos.')
        self.play(
            FadeOut(pertence), menor.animate.scale(0.6).shift(0.3 * RIGHT + 0.2 * DOWN)
        )
        legenda(self, 'Quando todo elemento de A também é elemento de B...')
        self.play(DrawBorderThenFill(grande), FadeIn(nome_b))
        legenda(self, '...a gente diz que A está contido em B.')
        self.play(Write(contido[0]), FadeIn(contido[1]))
        self.play(FadeIn(contido[2], shift=0.2 * UP))
        self.wait(2)
        limpar(self)


class NaturaisEInteiros(Parte):
    def construct(self):
        cab = cabecalho('Os números naturais')
        legenda(
            self, 'Os números naturais são os números que a gente usa pra contar...'
        )
        self.play(FadeIn(cab, shift=0.2 * DOWN))

        n = formula('\\mathbb{N} = \\{0, 1, 2, 3, 4, \\dots\\}', conforme(64, 44))
        caber(n, largura_max=0.9)
        n.next_to(cab, DOWN, buff=0.6)
        legenda(
            self,
            '...junto com o zero: zero, um, dois, três, quatro, e assim por diante.',
        )
        self.play(Write(n))

        # Reta dos naturais: o "+1" pula de número em número, sem nunca acabar.
        linha = reta(0, conforme(7, 4))
        linha.move_to(ponto(0, conforme(-0.1, 0.05)))
        legenda(
            self, 'Esses três pontinhos querem dizer que a lista continua pra sempre.'
        )
        self.play(Create(linha))
        pulos = VGroup()
        legenda(
            self,
            'Não existe um maior número natural, porque qualquer que seja o número, sempre dá pra somar 1.',
        )
        for i in range(conforme(6, 3)):
            inicio, fim = linha.n2p(i), linha.n2p(i + 1)
            pulo = CurvedArrow(
                inicio + 0.15 * UP, fim + 0.15 * UP, angle=-PI / 2, color=DESTAQUE
            )
            mais = formula('+1', conforme(32, 28), DESTAQUE).next_to(
                pulo, UP, buff=0.05
            )
            pulos.add(VGroup(pulo, mais))
            self.play(Create(pulo), FadeIn(mais), run_time=0.5)
        sempre = nota(
            conforme(
                'não existe um maior número natural: sempre dá para somar 1',
                'não existe um maior número natural:\nsempre dá para somar 1',
            ),
            color=TEXTO,
        )
        sempre.next_to(linha, DOWN, buff=0.7)
        self.play(FadeIn(sempre, shift=0.2 * UP))
        self.wait(1.5)
        self.play(FadeOut(pulos), FadeOut(sempre))

        # A convenção da série: o zero é natural; sem o zero, N*.
        convencao = VGroup(
            nota('se o zero é ou não natural depende do autor'),
            linhas('Nesta série, o zero é natural.', conforme(40, 30), DESTAQUE),
        ).arrange(DOWN, buff=0.25)
        caber(convencao, largura_max=0.9)
        convencao.next_to(linha, DOWN, buff=0.6)
        legenda(
            self,
            'Agora, um aviso honesto: se o zero é natural ou não depende do autor. Não tem resposta certa, é uma convenção.',
        )
        self.play(FadeIn(convencao[0]))
        legenda(self, 'Nesta série, o zero é natural.')
        self.play(Write(convencao[1]))
        self.wait(1)
        estrela = formula('\\mathbb{N}^* = \\{1, 2, 3, 4, \\dots\\}', conforme(64, 44))
        caber(estrela, largura_max=0.9)
        estrela.next_to(n, DOWN, buff=0.4)
        sem_zero = Cross(
            linha.numbers[0], stroke_color=ERRO, stroke_width=6, scale_factor=1.6
        )
        legenda(
            self,
            'Quando a gente quiser o conjunto sem o zero, vai usar um asterisco. E o asterisco quer dizer isso em qualquer conjunto numérico: Z estrela, por exemplo, são os inteiros sem o zero.',
        )
        self.play(TransformFromCopy(n, estrela), Create(sem_zero))
        self.wait(2)

        # Os inteiros: os naturais e os seus negativos, espelhados à esquerda do zero.
        cab_z = cabecalho('Os números inteiros')
        extremo = conforme(4, 2)
        linha_z = reta(-extremo, extremo)
        linha_z.move_to(linha)
        legenda(
            self, 'Os números inteiros são os naturais junto com os seus negativos.'
        )
        self.play(
            Transform(cab, cab_z),
            FadeOut(estrela),
            FadeOut(convencao),
            FadeOut(sem_zero),
            ReplacementTransform(linha, linha_z),
        )
        positivos = VGroup(
            *(Dot(linha_z.n2p(i), color=PRIMARIA) for i in range(1, extremo + 1))
        )
        negativos = VGroup(
            *(Dot(linha_z.n2p(-i), color=ERRO) for i in range(1, extremo + 1))
        )
        zero = Dot(linha_z.n2p(0), color=TEXTO, radius=0.1)
        self.play(FadeIn(positivos), FadeIn(zero))
        # Cada negativo nasce de uma cópia do positivo, girando em torno do zero.
        self.play(
            *(
                TransformFromCopy(p, q, path_arc=PI)
                for p, q in zip(positivos, negativos, strict=True)
            ),
            run_time=1.5,
        )
        if vertical():  # a lista inteira numa linha ficaria minúscula no 9:16
            z = VGroup(
                formula('\\mathbb{Z} = \\{\\dots, -3, -2, -1,', 44),
                formula('0, 1, 2, 3, \\dots\\}', 44),
            ).arrange(DOWN, buff=0.2)
        else:
            z = formula(
                '\\mathbb{Z} = \\{\\dots, -3, -2, -1, 0, 1, 2, 3, \\dots\\}', 64
            )
        caber(z, largura_max=0.9)
        z.move_to(n)
        legenda(
            self, '...menos 3, menos 2, menos 1, zero, 1, 2, 3, e assim por diante.'
        )
        self.play(FadeTransform(n, z))
        meio = nota('o zero não é positivo nem negativo').next_to(
            linha_z, DOWN, buff=0.6
        )
        legenda(self, 'O zero fica bem no meio: não é positivo nem negativo.')
        self.play(Indicate(zero, color=DESTAQUE), FadeIn(meio))
        self.wait(1)
        zahlen = VGroup(
            linhas('Zahlen', conforme(40, 34), PRIMARIA, slant=ITALIC),
            nota('(alemão) = "números"'),
        ).arrange(RIGHT, buff=0.3)
        caber(zahlen, largura_max=0.9)
        zahlen.next_to(meio, DOWN, buff=0.4)
        legenda(
            self,
            'E se você tá se perguntando por que a letra é Z: vem do alemão Zahlen, que quer dizer números.',
        )
        self.play(FadeIn(zahlen))
        self.wait(1)
        contem = formula('\\mathbb{N} \\subset \\mathbb{Z}', conforme(64, 52), DESTAQUE)
        contem.next_to(zahlen, DOWN, buff=0.6)
        legenda(self, 'Todo natural é inteiro, então N está contido em Z.')
        self.play(Write(contem))
        self.wait(2)
        limpar(self)


class Racionais(Parte):
    def construct(self):
        cab = cabecalho('Os números racionais')
        legenda(self, 'Agora entram as frações.')
        self.play(FadeIn(cab, shift=0.2 * DOWN))

        # A definição em partes, para destacar a barra ("tal que") e o Q ("quociente").
        # No 9:16 as condições vão em duas linhas (array), para a fórmula não encolher.
        if vertical():
            condicoes = (
                '\\begin{array}{l} a \\in \\mathbb{Z},\\ b \\in \\mathbb{Z} \\\\'
                ' b \\neq 0 \\end{array}'
            )
            delim, tamanho = '\\Bigg', 48
        else:
            condicoes = 'a \\in \\mathbb{Z},\\ b \\in \\mathbb{Z},\\ b \\neq 0'
            delim, tamanho = '\\Big', 60
        q = MathTex(
            '\\mathbb{Q}',
            f'= {delim}\\{{',
            '\\frac{a}{b}',
            f'\\;{delim}|\\;',
            condicoes,
            f'{delim}\\}}',
            font_size=tamanho,
        )
        caber(q, largura_max=0.92)
        q.next_to(cab, DOWN, buff=0.9)
        legenda(
            self,
            'Um número é racional quando dá pra escrever ele como uma fração de dois inteiros, com o de baixo diferente de zero.',
        )
        self.play(Write(q), run_time=2)
        barra = q[3]
        tal_que = nota('"tal que"', color=DESTAQUE).next_to(barra, DOWN, buff=0.4)
        quociente = nota('de quociente', color=PRIMARIA)
        # Acima da fórmula inteira (não só do Q), para não bater na fração a/b.
        quociente.next_to(q, UP, buff=0.2).align_to(q, LEFT)
        legenda(
            self,
            'Essa barra em pé se lê "tal que". Então Q é o conjunto das frações a sobre b tais que a e b são inteiros e b é diferente de zero.',
        )
        self.play(barra.animate.set_color(DESTAQUE), FadeIn(tal_que))
        legenda(self, 'E a letra Q vem de quociente, que é o resultado de uma divisão.')
        self.play(q[0].animate.set_color(PRIMARIA), FadeIn(quociente))
        self.wait(1.5)

        exemplos = VGroup(
            formula('\\frac{1}{2}'),
            formula('-\\frac{3}{4}'),
            formula('\\frac{7}{1}'),
            formula('0{,}25 = \\frac{1}{4}'),
        ).arrange(RIGHT, buff=conforme(1.0, 0.45))
        no_espaco(exemplos, tal_que)
        legenda(
            self,
            'Alguns exemplos: um meio, menos três quartos, sete sobre um, e 0,25, que é um quarto.',
        )
        self.play(
            LaggedStart(*(FadeIn(e, shift=0.2 * UP) for e in exemplos), lag_ratio=0.3)
        )
        self.wait(1.5)
        self.play(FadeOut(exemplos), FadeOut(tal_que), FadeOut(quociente))

        # A pegadinha: dízimas periódicas também são racionais.
        aviso = linhas(
            conforme(
                'dízimas periódicas também são racionais',
                'dízimas periódicas\ntambém são racionais',
            ),
            conforme(40, 30),
            ALERTA,
        )
        aviso.move_to(ponto(0, conforme(0.05, 0.15)))
        legenda(
            self,
            'E aqui tem uma pegadinha que derruba muita gente: dízimas periódicas também são racionais.',
        )
        self.play(FadeIn(aviso))
        dizima = formula('0{,}3', conforme(72, 56))
        dizima.next_to(aviso, DOWN, buff=0.6)
        legenda(self, 'O 0,333... tem infinitas casas decimais...')
        self.play(FadeIn(dizima))
        for casas in ('0{,}33', '0{,}333', '0{,}3333', '0{,}333\\dots'):
            nova = formula(casas, conforme(72, 56)).move_to(dizima, aligned_edge=LEFT)
            self.play(Transform(dizima, nova), run_time=0.4)
        igual = formula('0{,}333\\dots = \\frac{1}{3}', conforme(72, 56))
        igual.move_to(dizima, aligned_edge=LEFT)
        igual.set_x(0)
        legenda(
            self,
            '...mas é igual a um terço. Todo número cuja expansão decimal termina, ou se repete em algum momento, é racional.',
        )
        self.play(TransformMatchingShapes(dizima, igual))
        self.wait(1.5)
        self.play(FadeOut(aviso), FadeOut(igual))

        # Todo inteiro é racional: n = n/1, com denominador 1 (diferente de zero).
        inteiro = formula('n = \\frac{n}{1}', conforme(72, 56))
        inteiro.move_to(ponto(0, conforme(0.0, 0.1)))
        cadeia = formula(
            '\\mathbb{N} \\subset \\mathbb{Z} \\subset \\mathbb{Q}',
            conforme(72, 56),
            DESTAQUE,
        )
        cadeia.next_to(inteiro, DOWN, buff=0.8)
        legenda(
            self,
            'E os inteiros? Todo inteiro n pode ser escrito como n sobre 1, e 1 é diferente de zero.',
        )
        self.play(Write(inteiro))
        self.wait(1)
        legenda(
            self,
            'Então todo inteiro é racional: os naturais estão dentro dos inteiros, que estão dentro dos racionais.',
        )
        self.play(Write(cadeia))
        self.wait(2)
        limpar(self)


class RetaEIrracionais(Parte):
    def construct(self):
        cab = cabecalho('A reta numérica e os números irracionais')
        legenda(
            self,
            'Agora imagina uma reta com o zero marcado, o 1 um pouco à direita, e todos os outros números espalhados: os positivos pra direita, os negativos pra esquerda, as frações entre eles.',
        )
        self.play(FadeIn(cab, shift=0.2 * DOWN))

        # A reta: cada ponto um número. Entre duas frações sempre cabe a média.
        linha = reta(conforme(-2, -1), conforme(3, 2), largura=0.88)
        linha.move_to(ponto(0, conforme(-0.25, -0.1)))
        legenda(
            self,
            'A ideia é que cada ponto da reta corresponda a um número, e cada número a um ponto.',
        )
        self.play(Create(linha))

        def marca(valor, rotulo, cor=PRIMARIA):
            ponto_ = Dot(linha.n2p(valor), color=cor)
            texto = formula(rotulo, conforme(40, 34), cor).next_to(
                ponto_, UP, buff=0.15
            )
            return VGroup(ponto_, texto)

        meio = marca(0.5, '\\frac{1}{2}')
        legenda(self, 'Os racionais parecem preencher a reta inteira...')
        self.play(FadeIn(meio, shift=0.2 * DOWN))
        quarto = marca(0.25, '\\frac{1}{4}')
        tres_oitavos = marca(0.375, '\\frac{3}{8}')
        tres_oitavos[1].next_to(tres_oitavos[0], DOWN, buff=0.5)
        media = nota('a média das duas').next_to(linha, DOWN, buff=1.0)
        legenda(
            self,
            '...porque entre duas frações quaisquer sempre cabe outra. A média das duas, por exemplo.',
        )
        self.play(FadeIn(quarto, shift=0.2 * DOWN), FadeIn(media))
        self.play(FadeIn(tres_oitavos, shift=0.2 * UP))
        self.wait(1)
        legenda(self, 'Mas a reta tem buracos que as frações não cobrem.')
        self.play(FadeOut(VGroup(meio, quarto, tres_oitavos, media)))

        # Quadrado de lado 1 apoiado na reta a partir do zero; a diagonal gira como
        # um compasso em torno do zero até deitar na reta e marcar a raiz de 2.
        unidade = linha.n2p(1)[0] - linha.n2p(0)[0]
        origem = linha.n2p(0)
        quadrado = Square(unidade, color=TEXTO).move_to(origem, aligned_edge=DL)
        diagonal = Line(
            origem, origem + unidade * (RIGHT + UP), color=ALERTA, stroke_width=6
        )
        legenda(
            self,
            'Lembra da diagonal do quadrado? Desenha um quadrado de lado 1 apoiado na reta, a partir do zero...',
        )
        self.play(Create(quadrado))
        self.play(Create(diagonal))
        traco_compasso = Arc(
            radius=diagonal.get_length(),
            start_angle=PI / 4,
            angle=-PI / 4,
            arc_center=origem,
            color=ALERTA,
            stroke_opacity=0.5,
        )
        legenda(self, '...e gira a diagonal com um compasso até ela deitar na reta.')
        self.play(
            Rotate(diagonal, -PI / 4, about_point=origem),
            Create(traco_compasso),
            run_time=2,
        )
        raiz = Dot(linha.n2p(np.sqrt(2)), color=ALERTA, radius=0.1)
        rotulo = formula('\\sqrt{2}', conforme(40, 32), ALERTA).next_to(
            raiz, DOWN, buff=0.5
        )
        legenda(self, 'Ela cai num ponto, o raiz de 2...')
        self.play(FadeIn(raiz, scale=2), Write(rotulo))
        nenhuma = nota(
            conforme(
                'esse ponto não corresponde a nenhuma fração de inteiros',
                'esse ponto não corresponde a\nnenhuma fração de inteiros',
            ),
            color=TEXTO,
        )
        nenhuma.next_to(rotulo, DOWN, buff=0.4).set_x(0)
        irr = linhas('irracionais', conforme(44, 36), ALERTA).next_to(
            nenhuma, DOWN, buff=0.4
        )
        legenda(self, '...e esse ponto não corresponde a nenhuma fração de inteiros.')
        self.play(FadeIn(nenhuma))
        legenda(self, 'Os números da reta que não são racionais se chamam irracionais.')
        self.play(Write(irr))
        self.wait(2)
        self.play(
            FadeOut(
                VGroup(
                    linha,
                    quadrado,
                    diagonal,
                    traco_compasso,
                    raiz,
                    rotulo,
                    nenhuma,
                    irr,
                )
            )
        )

        # A pegadinha: pi = pi/1 é uma fração, mas não de dois inteiros.
        pi = formula('\\pi = \\frac{\\pi}{1}', conforme(80, 64))
        pi.move_to(ponto(0, conforme(0.25, 0.3)))
        exige = VGroup(
            linhas('fração', conforme(40, 32)),
            linhas('de dois inteiros', conforme(40, 32), DESTAQUE),
        ).arrange(RIGHT, buff=0.25)
        caber(exige, largura_max=0.9)
        exige.next_to(pi, DOWN, buff=0.8)
        legenda(
            self,
            'Agora, cuidado com um detalhe. Não basta dizer "não pode ser escrito como a sobre b". Afinal, pi é igual a pi sobre 1, e isso é uma fração!',
        )
        self.play(Write(pi))
        self.wait(0.5)
        legenda(
            self,
            'O que torna o pi irracional é que não existe nenhuma forma de escrever ele como fração...',
        )
        self.play(FadeIn(exige[0]))
        legenda(self, '...de dois inteiros. Essa exigência é o coração da definição.')
        self.play(FadeIn(exige[1], shift=0.2 * UP))
        self.play(Circumscribe(exige[1], color=DESTAQUE))
        self.wait(1.5)
        self.play(FadeOut(pi), FadeOut(exige))

        # Expansão decimal infinita e não periódica.
        expansoes = VGroup(
            formula('\\sqrt{2} = 1{,}41421356\\dots', color=ALERTA),
            formula('\\pi = 3{,}14159265\\dots', color=ALERTA),
            formula('e = 2{,}71828182\\dots', color=ALERTA),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        caber(expansoes, largura_max=0.85)
        descricao = nota('infinita e não periódica')
        simbolo = VGroup(
            formula('\\mathbb{I}', conforme(80, 64), ALERTA),
            linhas('irracionais', conforme(40, 32)),
        ).arrange(RIGHT, buff=0.3)
        bloco = VGroup(expansoes, descricao, simbolo).arrange(DOWN, buff=0.6)
        no_espaco(bloco, cab)
        legenda(
            self,
            'A expansão decimal de um irracional é infinita e não periódica: as casas nunca acabam e nunca entram num padrão que se repete. Raiz de 2, pi, o número de Euler...',
        )
        self.play(LaggedStart(*(Write(e) for e in expansoes), lag_ratio=0.5))
        self.play(FadeIn(descricao))
        self.wait(1)
        legenda(
            self,
            'Nos livros brasileiros, o conjunto dos irracionais costuma ser indicado por esse I. E como um número não pode ser racional e irracional ao mesmo tempo, esses dois conjuntos não têm nenhum elemento em comum.',
        )
        self.play(FadeIn(simbolo, shift=0.2 * UP))
        self.wait(2)
        limpar(self)


class RaizDeDoisIrracional(Parte):
    def construct(self):
        cab = cabecalho('Por que √2 é irracional?')
        legenda(
            self,
            'Mas por que raiz de 2 é irracional? Pra quem tá curioso, dá pra provar.',
        )
        self.play(FadeIn(cab, shift=0.2 * DOWN))

        # Cada passo é uma linha: fórmula (ou frase) e, ao lado, a justificativa.
        t = conforme(44, 34)
        passos = [
            (
                formula('\\sqrt{2} = \\frac{a}{b}', t),
                'suponha o contrário\n(fração simplificada ao máximo)',
            ),
            (formula('a^2 = 2b^2', t), 'elevando ao quadrado'),
            (linhas('a é par', t * 0.8), 'o quadrado de um ímpar é ímpar'),
            (formula('a = 2k \\;\\Rightarrow\\; b^2 = 2k^2', t), '4k² = 2b²'),
            (linhas('b é par', t * 0.8), 'pelo mesmo motivo'),
        ]
        linhas_prova = VGroup()
        for expr, porque in passos:
            justificativa = nota(porque, font_size=conforme(26, 22))
            if vertical():
                linhas_prova.add(VGroup(expr, justificativa).arrange(DOWN, buff=0.12))
            else:
                linhas_prova.add(VGroup(expr, justificativa).arrange(RIGHT, buff=0.6))
        linhas_prova.arrange(DOWN, buff=conforme(0.35, 0.35))
        # No 16:9 as fórmulas ficam numa coluna à esquerda e as justificativas à direita.
        if not vertical():
            x_expr = max(linha[0].width for linha in linhas_prova)
            for linha in linhas_prova:
                linha[0].set_x(-x_expr / 2 - 0.4)
                linha[1].next_to([0, linha[0].get_y(), 0], RIGHT, buff=0.2)
        contradicao = linhas('Contradição!', conforme(56, 44), ERRO)
        fator = nota('a e b têm o fator 2 em comum', color=ERRO)
        fim = VGroup(contradicao, fator).arrange(DOWN, buff=0.15)
        tudo = VGroup(linhas_prova, fim).arrange(DOWN, buff=0.5)
        no_espaco(tudo, cab)

        falas = [
            'Vamos supor o contrário: que raiz de 2 é igual a a sobre b, com a e b inteiros, b diferente de zero, e a fração já simplificada ao máximo.',
            'Elevando ao quadrado, 2 é a ao quadrado sobre b ao quadrado. Ou seja, a ao quadrado é igual a 2 b ao quadrado.',
            'Então a ao quadrado é par. E por isso a também é par, porque o quadrado de um ímpar é ímpar.',
            'Escrevendo a como 2k, fica 4 k ao quadrado igual a 2 b ao quadrado, ou seja, b ao quadrado é igual a 2 k ao quadrado.',
            'Pelo mesmo motivo, b também é par.',
        ]
        for linha, fala in zip(linhas_prova, falas, strict=True):
            legenda(self, fala)
            self.play(FadeIn(linha[0], shift=0.2 * UP))
            self.play(FadeIn(linha[1]), run_time=0.6)
            self.wait(0.6)
        legenda(
            self,
            'Mas se a e b são pares, os dois têm o fator 2 em comum, e a fração não tava simplificada. Contradição! Então a suposição era falsa, e raiz de 2 não é racional.',
        )
        self.play(Write(contradicao), FadeIn(fator))
        self.play(Indicate(contradicao, color=ERRO))
        self.wait(2)
        limpar(self)


class ConjuntosNumericos(Parte):
    def construct(self):
        cab = cabecalho('Os números reais')
        legenda(
            self,
            'Por fim, os números reais são todos os números da reta, sem buraco nenhum.',
        )
        self.play(FadeIn(cab, shift=0.2 * DOWN))

        r = MathTex(
            '\\mathbb{R}',
            '=',
            '\\mathbb{Q}',
            '\\cup',
            '\\mathbb{I}',
            font_size=conforme(80, 64),
        )
        r[2].set_color(PRIMARIA)
        r[4].set_color(ALERTA)
        r.next_to(cab, DOWN, buff=0.6)
        uniao = nota('∪: "união"').next_to(r, DOWN, buff=0.3)
        legenda(
            self,
            'Cada número real é racional ou irracional, nunca as duas coisas. Por isso, R é Q união I.',
        )
        self.play(Write(r))
        legenda(
            self,
            'Esse símbolo se lê "união": a gente junta os elementos dos dois conjuntos.',
        )
        self.play(r[3].animate.set_color(DESTAQUE), FadeIn(uniao))

        # A reta da figura do artigo: racionais em azul, irracionais em laranja.
        linha = NumberLine(
            x_range=[-2, conforme(4, 3.5), 1],
            length=0.88 * formato.largura(),
            color=TEXTO_SUAVE,
        )
        linha.move_to(ponto(0, conforme(-0.3, -0.2)))
        racionais = [
            (-2, '-2'),
            (-1, '-1'),
            (0, '0'),
            (0.5, '\\frac{1}{2}'),
            (1, '1'),
            (2, '2'),
        ]
        irracionais = [(np.sqrt(2), '\\sqrt{2}'), (np.pi, '\\pi')]
        tamanho = conforme(40, 30)
        marcas_q = VGroup(
            *(
                VGroup(
                    Dot(linha.n2p(v), color=PRIMARIA),
                    formula(rot, tamanho, PRIMARIA).next_to(
                        linha.n2p(v), DOWN, buff=0.25
                    ),
                )
                for v, rot in racionais
            )
        )
        marcas_i = VGroup(
            *(
                VGroup(
                    Dot(linha.n2p(v), color=ALERTA),
                    formula(rot, tamanho, ALERTA).next_to(linha.n2p(v), UP, buff=0.25),
                )
                for v, rot in irracionais
            )
        )
        legenda(self, 'Na reta, alguns racionais, em azul...')
        self.play(Create(linha))
        self.play(
            LaggedStart(*(FadeIn(m, shift=0.1 * UP) for m in marcas_q), lag_ratio=0.15)
        )
        legenda(self, '...e alguns irracionais, em laranja.')
        self.play(
            LaggedStart(*(FadeIn(m, shift=0.1 * DOWN) for m in marcas_i), lag_ratio=0.3)
        )
        semburaco = nota('todos os números da reta, sem buraco nenhum', color=TEXTO)
        caber(semburaco, largura_max=0.9)
        semburaco.next_to(linha, DOWN, buff=1.1)
        self.play(FadeIn(semburaco))
        self.wait(2)
        self.play(
            FadeOut(VGroup(linha, marcas_q, marcas_i, semburaco, uniao)), FadeOut(r)
        )

        # O diagrama: N dentro de Z dentro de Q; I ao lado de Q; os dois dentro de R.
        def caixa(largura, altura, cor):
            return RoundedRectangle(
                width=largura,
                height=altura,
                corner_radius=0.25,
                color=cor,
                fill_opacity=0.08,
            )

        def rotulo(caixa_, tex, cor):
            return formula(tex, conforme(60, 52), cor).next_to(
                caixa_.get_corner(UL), DR, buff=0.12
            )

        n = caixa(1.6, 1.1, SECUNDARIA)
        z = caixa(2.8, 2.0, TERCIARIA)
        q = caixa(4.0, 2.9, PRIMARIA)
        # Cada caixa um pouco para baixo e para a direita da de fora, deixando o
        # canto de cima à esquerda livre para o nome do conjunto.
        z.move_to(q.get_center() + 0.3 * DOWN + 0.3 * RIGHT)
        n.move_to(z.get_center() + 0.25 * DOWN + 0.3 * RIGHT)
        i = caixa(2.2, 2.9, ALERTA)
        i.next_to(q, lado_a_lado(), buff=0.4)
        if vertical():
            i.stretch_to_fit_width(q.width).stretch_to_fit_height(1.4).next_to(
                q, DOWN, buff=0.35
            )
        dentro = VGroup(q, i)
        rr = caixa(dentro.width + 1.0, dentro.height + 1.1, TEXTO)
        rr.move_to(dentro.get_center() + 0.25 * UP)
        nomes = VGroup(
            rotulo(n, '\\mathbb{N}', SECUNDARIA),
            rotulo(z, '\\mathbb{Z}', TERCIARIA),
            rotulo(q, '\\mathbb{Q}', PRIMARIA),
            rotulo(i, '\\mathbb{I}', ALERTA),
            rotulo(rr, '\\mathbb{R}', TEXTO),
        )
        diagrama = VGroup(rr, q, z, n, i, nomes)
        descricao = formula(
            '\\mathbb{N} \\subset \\mathbb{Z} \\subset \\mathbb{Q} \\subset \\mathbb{R}'
            '\\qquad \\mathbb{I} \\subset \\mathbb{R}',
            conforme(48, 34),
        )
        caber(descricao, largura_max=0.9)
        bloco = VGroup(diagrama, descricao).arrange(DOWN, buff=0.5)
        no_espaco(bloco, cab)

        legenda(
            self,
            'E a relação entre os conjuntos: os naturais dentro dos inteiros, os inteiros dentro dos racionais...',
        )
        for c, nome in ((n, nomes[0]), (z, nomes[1]), (q, nomes[2])):
            self.play(DrawBorderThenFill(c), FadeIn(nome), run_time=0.9)
        legenda(
            self,
            '...e repara que os irracionais não estão dentro dos racionais: os dois ficam lado a lado...',
        )
        self.play(DrawBorderThenFill(i), FadeIn(nomes[3]))
        legenda(self, '...e ambos estão dentro dos reais.')
        self.play(DrawBorderThenFill(rr), FadeIn(nomes[4]))
        self.play(Write(descricao))
        self.wait(2.5)
        limpar(self)


# ---------------------------------------------------------------------------
# O que é um axioma
# ---------------------------------------------------------------------------


def bispo(color=TEXTO):
    """Bispo de xadrez estilizado: cabeça, corpo em triângulo e base."""
    cabeca = (
        Circle(radius=0.09).set_fill(color, 1).set_stroke(width=0).move_to(0.32 * UP)
    )
    corpo = Polygon([-0.17, -0.2, 0], [0.17, -0.2, 0], [0, 0.26, 0])
    corpo.set_fill(color, 1).set_stroke(width=0)
    base = Rectangle(width=0.44, height=0.1).set_fill(color, 1).set_stroke(width=0)
    base.move_to(0.25 * DOWN)
    return VGroup(cabeca, corpo, base)


def cisne(color=TEXTO):
    """Cisne estilizado: corpo, pescoço curvo, cabeça e bico."""
    corpo = Ellipse(width=0.9, height=0.4).set_fill(color, 1).set_stroke(width=0)
    pescoco = CubicBezier(
        [0.3, 0.05, 0], [0.55, 0.3, 0], [0.15, 0.55, 0], [0.35, 0.75, 0]
    )
    pescoco.set_stroke(color, 8)
    cabeca = (
        Circle(radius=0.07)
        .set_fill(color, 1)
        .set_stroke(width=0)
        .move_to([0.38, 0.77, 0])
    )
    bico = Polygon([0.43, 0.8, 0], [0.43, 0.73, 0], [0.56, 0.76, 0])
    bico.set_fill(ALERTA, 1).set_stroke(width=0)
    return VGroup(corpo, pescoco, cabeca, bico).move_to(ORIGIN)


class OQueEAxioma(Parte):
    def construct(self):
        cab = cabecalho('O que é um axioma, afinal?')
        legenda(self, 'Agora, a pergunta principal: o que é um axioma, afinal?')
        self.play(FadeIn(cab, shift=0.2 * DOWN))

        # A cadeia de "por quês" desce até parar nos axiomas.
        t = conforme(34, 28)
        cadeia = VGroup(
            formula('2 + 3 = 5', conforme(60, 52)),
            linhas('contando nos dedos', t),
            linhas('por que contar nos dedos funciona?', t),
            linhas('por que vale para qualquer\npar de números?', t),
        )
        caixa_axiomas = VGroup(
            linhas('axiomas', conforme(48, 40), DESTAQUE),
            nota('aceitos como verdadeiros sem prova,\ncomo ponto de partida'),
        ).arrange(DOWN, buff=0.15)
        moldura = SurroundingRectangle(
            caixa_axiomas, color=DESTAQUE, buff=0.25, corner_radius=0.1
        )
        fundo = VGroup(caixa_axiomas, moldura)
        degraus = VGroup(*cadeia, fundo).arrange(DOWN, buff=0.7)
        porques = VGroup(
            *(
                VGroup(
                    Arrow(a.get_bottom(), b.get_top(), buff=0.1, color=TEXTO_SUAVE),
                    nota('por quê?', font_size=conforme(24, 20), color=ALERTA),
                )
                for a, b in zip(degraus[:-1], degraus[1:], strict=True)
            )
        )
        for seta, rotulo in porques:
            rotulo.next_to(seta, RIGHT, buff=0.15)
        tudo = VGroup(degraus, porques)
        no_espaco(tudo, cab)

        legenda(self, 'Imagina que alguém te pergunta por que 2 mais 3 dá 5.')
        self.play(Write(degraus[0]))
        legenda(
            self,
            'Você responde contando nos dedos. Mas por que contar nos dedos funciona? E por que essa regra vale pra qualquer par de números?',
        )
        for seta, degrau in zip(porques[:-1], degraus[1:-1], strict=True):
            self.play(GrowArrow(seta[0]), FadeIn(seta[1]), run_time=0.6)
            self.play(FadeIn(degrau, shift=0.2 * DOWN), run_time=0.8)
        legenda(self, 'Em algum momento, toda cadeia de por quês precisa parar.')
        self.play(GrowArrow(porques[-1][0]), FadeIn(porques[-1][1]), run_time=0.6)
        legenda(
            self,
            'Em matemática, ela para nos axiomas: afirmações que a gente aceita como verdadeiras sem prova, como ponto de partida. A partir delas, todo o resto é deduzido com raciocínio lógico.',
        )
        self.play(FadeIn(caixa_axiomas, shift=0.2 * DOWN), Create(moldura))
        self.wait(2)
        self.play(FadeOut(tudo))

        # Xadrez: ninguém prova que o bispo anda na diagonal; essa é a regra.
        n = 5
        lado = conforme(0.8, 0.6)
        casas = VGroup(
            *(
                Square(lado, stroke_width=0)
                .set_fill(GRADE if (i + j) % 2 else FUNDO, 1)
                .move_to([j * lado, -i * lado, 0])
                for i in range(n)
                for j in range(n)
            )
        )
        borda_tab = SurroundingRectangle(
            casas, buff=0, color=TEXTO_SUAVE, stroke_width=2
        )
        tabuleiro = VGroup(casas, borda_tab)
        peca = bispo().scale(lado / 0.7)
        frase = nota(
            'ninguém "prova" que o bispo anda na diagonal:\nessa é a regra', color=TEXTO
        )
        outra = nota('se você mudar a regra,\nainda tem um jogo, só que outro')
        texto = VGroup(frase, outra).arrange(DOWN, buff=0.4)
        cena_xadrez = VGroup(tabuleiro, texto).arrange(
            lado_a_lado(), buff=conforme(1.2, 0.6)
        )
        no_espaco(cena_xadrez, cab)
        peca.move_to(casas[n * (n - 1)])  # canto de baixo à esquerda
        legenda(self, 'Uma boa analogia são as regras do xadrez.')
        self.play(FadeIn(tabuleiro), FadeIn(peca))
        legenda(self, 'Ninguém prova que o bispo anda na diagonal.')
        for k in range(1, n):
            self.play(peca.animate.move_to(casas[n * (n - 1 - k) + k]), run_time=0.45)
        legenda(self, 'Essa é a regra, e o jogo é o que sai dela.')
        self.play(FadeIn(frase))
        self.wait(1)
        legenda(self, 'Se você muda a regra, ainda tem um jogo. Só que outro.')
        self.play(FadeIn(outra))
        self.wait(1.5)
        self.play(FadeOut(VGroup(tabuleiro, peca, texto)))

        # Linha do tempo: Euclides, as geometrias do século XIX e Peano.
        tam = conforme(30, 26)
        marcos = VGroup(
            VGroup(
                linhas('300 a.C.', tam, DESTAQUE),
                linhas('Euclides', tam, PRIMARIA),
                nota(
                    'Os Elementos:\n5 postulados e\n5 noções comuns',
                    font_size=tam * 0.8,
                ),
            ),
            VGroup(
                linhas('século XIX', tam, DESTAQUE),
                linhas('Lobachevsky, Bolyai\ne Riemann', tam, PRIMARIA),
                nota(
                    'trocam o 5º postulado:\ngeometrias diferentes', font_size=tam * 0.8
                ),
            ),
            VGroup(
                linhas('1889', tam, DESTAQUE),
                linhas('Peano', tam, PRIMARIA),
                nota(
                    'axiomas dos naturais:\ntodo número tem\num sucessor',
                    font_size=tam * 0.8,
                ),
            ),
        )
        for m in marcos:
            m.arrange(DOWN, buff=0.2)
        marcos.arrange(
            lado_a_lado(), buff=conforme(1.0, 0.5), aligned_edge=conforme(UP, ORIGIN)
        )
        no_espaco(marcos, cab)
        falas = [
            'E essa ideia é antiga. Lá por 300 antes de Cristo, Euclides escreveu Os Elementos e construiu toda a geometria da época a partir de cinco postulados e cinco noções comuns. Eram essas noções comuns que a tradição grega chamava de axiomas.',
            'Mais de dois mil anos depois, no século dezenove, Lobachevsky, Bolyai e Riemann mostraram que, trocando o quinto postulado por outro, surgem geometrias diferentes, mas igualmente coerentes. Igualzinho a mudar uma regra do jogo.',
            'E os números? Em 1889, o italiano Giuseppe Peano publicou uma lista de axiomas pros naturais, baseada na ideia de que todo número tem um sucessor.',
        ]
        for m, fala in zip(marcos, falas, strict=True):
            legenda(self, fala)
            self.play(FadeIn(m, shift=0.2 * UP))
            self.wait(1)
        self.wait(1.5)
        limpar(self)


class AxiomaDefinicaoTeorema(Parte):
    def construct(self):
        cab = cabecalho('Axioma, definição e teorema')
        legenda(
            self,
            'Antes de continuar, três palavras que vão aparecer bastante e que não são a mesma coisa.',
        )
        self.play(FadeIn(cab, shift=0.2 * DOWN))

        # Três cartões, cada um com o que a palavra quer dizer e o exemplo do artigo.
        dados = [
            (
                'Axioma',
                PRIMARIA,
                'aceito sem prova',
                'a ordem da soma\nnão altera o resultado',
            ),
            (
                'Definição',
                SECUNDARIA,
                'dá nome a algo novo\na partir do que já temos',
                'subtrair b é somar\no oposto de b',
            ),
            (
                'Teorema',
                ALERTA,
                'se prova a partir dos\naxiomas e das definições',
                'qualquer número\nvezes zero dá zero',
            ),
        ]
        cartoes = VGroup()
        for nome, cor, sentido, ilustracao in dados:
            conteudo = VGroup(
                linhas(nome, conforme(40, 34), cor),
                nota(sentido, color=TEXTO),
                nota('ex.: ' + ilustracao),
            ).arrange(DOWN, buff=0.3)
            caixa = SurroundingRectangle(
                conteudo, color=cor, buff=0.3, corner_radius=0.15
            )
            cartoes.add(VGroup(caixa, conteudo))
        # Caixas do mesmo tamanho, para os cartões ficarem alinhados.
        largura_c = max(c[0].width for c in cartoes)
        altura_c = max(c[0].height for c in cartoes)
        for c in cartoes:
            c[0].stretch_to_fit_width(largura_c).stretch_to_fit_height(altura_c)
            c[0].move_to(c[1])
        cartoes.arrange(lado_a_lado(), buff=conforme(0.4, 0.3))
        no_espaco(cartoes, cab)
        falas = [
            'Axioma é o que a gente aceita sem prova. Por exemplo: a ordem da soma não altera o resultado.',
            'Definição dá nome a algo novo a partir do que já existe. Tipo: subtrair b é somar o oposto de b.',
            'E teorema, ou propriedade, é uma afirmação que se prova a partir dos axiomas e das definições. Como: qualquer número vezes zero dá zero.',
        ]
        for c, fala in zip(cartoes, falas, strict=True):
            legenda(self, fala)
            self.play(Create(c[0]), FadeIn(c[1]))
            self.wait(1.2)
        self.wait(1)
        self.play(FadeOut(cartoes))

        # Um exemplo não prova nada.
        aviso = linhas('um exemplo não prova nada', conforme(44, 34), DESTAQUE)
        ilustracao = formula('2 + 9 = 9 + 2')
        cisnes = VGroup(*(cisne() for _ in range(3))).arrange(RIGHT, buff=0.4)
        cisnes_txt = nota('não prova que todo cisne é branco')
        bloco_cisnes = VGroup(cisnes, cisnes_txt).arrange(DOWN, buff=0.3)
        exemplo_txt = nota('não prova que a ordem\nda soma nunca importa')
        bloco_ex = VGroup(ilustracao, exemplo_txt).arrange(DOWN, buff=0.3)
        lado = VGroup(bloco_ex, bloco_cisnes).arrange(
            lado_a_lado(), buff=conforme(1.5, 0.7)
        )
        tudo = VGroup(aviso, lado).arrange(DOWN, buff=0.8)
        no_espaco(tudo, cab)
        legenda(
            self,
            'E um último aviso, talvez o mais importante: um exemplo não prova nada.',
        )
        self.play(Write(aviso))
        legenda(
            self,
            'Ver que 2 mais 9 é igual a 9 mais 2 não prova que a ordem da soma nunca importa...',
        )
        self.play(FadeIn(ilustracao), FadeIn(exemplo_txt))
        legenda(
            self,
            '...assim como ver três cisnes brancos não prova que todo cisne é branco.',
        )
        self.play(
            LaggedStart(*(FadeIn(c, shift=0.2 * LEFT) for c in cisnes), lag_ratio=0.3)
        )
        legenda(
            self,
            'Os exemplos servem pra ilustrar cada regra. Quem garante que ela vale pra todos os números é o axioma, ou a prova do teorema.',
        )
        self.play(FadeIn(cisnes_txt))
        self.wait(2)
        self.play(FadeOut(tudo))

        # Os axiomas de corpo valem em R, e cada um segue a mesma ordem.
        corpo = VGroup(
            linhas('axiomas de corpo', conforme(44, 36), PRIMARIA),
            formula('\\text{valem em } \\mathbb{R}', conforme(44, 36)),
        ).arrange(DOWN, buff=0.25)
        etapas = ['enunciado', 'em palavras', 'exemplo', 'contraexemplo']
        cores = [TEXTO, TEXTO, SECUNDARIA, ERRO]
        roteiro = VGroup(
            *(
                linhas(e, conforme(32, 28), c)
                for e, c in zip(etapas, cores, strict=True)
            )
        )
        roteiro.arrange(lado_a_lado(), buff=conforme(0.9, 0.35))
        setas = VGroup(
            *(
                Arrow(
                    a.get_edge_center(lado_a_lado()),
                    b.get_edge_center(-lado_a_lado()),
                    buff=0.12,
                    color=TEXTO_SUAVE,
                )
                for a, b in zip(roteiro[:-1], roteiro[1:], strict=True)
            )
        )
        tudo = VGroup(corpo, VGroup(roteiro, setas)).arrange(DOWN, buff=0.9)
        no_espaco(tudo, cab)
        legenda(
            self,
            'Os axiomas que a gente vai ver valem nos números reais. Um conjunto com soma e multiplicação que obedecem essas regras se chama corpo, por isso elas são conhecidas como axiomas de corpo. Algumas falham em conjuntos menores, como os naturais e os inteiros.',
        )
        self.play(FadeIn(corpo))
        legenda(
            self,
            'E pra cada axioma, a gente segue sempre a mesma ordem: o enunciado, o que ele quer dizer em palavras, um exemplo e, quando tiver, um contraexemplo, uma situação em que a regra falha.',
        )
        self.play(FadeIn(roteiro[0]))
        for s, e in zip(setas, roteiro[1:], strict=True):
            self.play(GrowArrow(s), FadeIn(e), run_time=0.6)
        self.wait(2)
        limpar(self)


# ---------------------------------------------------------------------------
# Axiomas da soma
# ---------------------------------------------------------------------------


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


class ExistenciaDaSoma(Parte):
    def construct(self):
        cab = cabecalho('Axiomas da soma')
        legenda(self, 'Começando pelos axiomas da soma.')
        self.play(FadeIn(cab, shift=0.2 * DOWN))

        bloco = enunciado(
            'Existência e unicidade da soma',
            '\\text{para quaisquer } a, b \\in \\mathbb{R}',
            'a + b = c',
        )
        unico = nota('existe um único número real c', color=DESTAQUE)
        topo = VGroup(bloco, unico).arrange(DOWN, buff=0.3)
        caber(topo, largura_max=0.9)
        topo.next_to(cab, DOWN, buff=0.4)
        legenda(
            self,
            'Primeiro, existência e unicidade da soma. Pra quaisquer a e b reais...',
        )
        self.play(FadeIn(bloco[0]), FadeIn(bloco[1]))
        legenda(self, '...existe um único número real c tal que a mais b é igual a c.')
        self.play(Write(bloco[2]))
        self.play(FadeIn(unico))
        self.wait(1)

        palavras = nota(
            'somar dois números reais sempre dá\num número real, e sempre o mesmo',
            color=TEXTO,
        )
        no_espaco(palavras, topo)
        legenda(
            self,
            'Em palavras: somar dois números reais sempre dá um número real, e sempre o mesmo. Existência quer dizer que a soma sempre tem resultado. Unicidade, que esse resultado é um só.',
        )
        self.play(FadeIn(palavras))
        self.wait(2)
        self.play(FadeOut(palavras))

        # Exemplo: 4 + 3 = 7, e não outro resultado.
        segunda = VGroup(nota('segunda-feira'), formula('4 + 3 = 7')).arrange(
            DOWN, buff=0.2
        )
        terca = VGroup(nota('terça-feira'), formula('4 + 3 = 8')).arrange(
            DOWN, buff=0.2
        )
        dias = VGroup(segunda, terca).arrange(RIGHT, buff=conforme(2.0, 0.8))
        ilustracao = VGroup(rotulo_parte('Exemplo', SECUNDARIA), dias).arrange(
            DOWN, buff=0.4
        )
        no_espaco(ilustracao, topo)
        legenda(
            self,
            'Parece óbvio demais pra ser regra, mas pensa no que aconteceria sem ela. Se 4 mais 3 desse 7 numa segunda-feira...',
        )
        self.play(FadeIn(ilustracao[0]), FadeIn(segunda))
        self.wait(0.5)
        legenda(self, '...e 8 numa terça, nenhuma conta faria sentido.')
        self.play(FadeIn(terca))
        cruz = Cross(terca, stroke_color=ERRO, stroke_width=8, scale_factor=1.1)
        legenda(
            self,
            'É a unicidade que garante que, se dois números são iguais, somar a mesma coisa aos dois mantém a igualdade. A gente vai usar isso o tempo todo.',
        )
        self.play(Create(cruz))
        self.wait(1.5)
        self.play(FadeOut(ilustracao), FadeOut(cruz))

        # Contraexemplo: nos ímpares, 3 + 5 = 8 sai do conjunto.
        regiao = Ellipse(width=3.4, height=2.0, color=PRIMARIA, fill_opacity=0.1)
        nome = linhas('ímpares', conforme(30, 26), PRIMARIA).next_to(
            regiao, UP, buff=0.1
        )
        numeros = VGroup(*(formula(str(k), conforme(40, 34)) for k in (1, 3, 5, 7, 9)))
        for k, (x, y) in zip(
            numeros,
            [(-1.1, 0.3), (-0.4, -0.4), (0.3, 0.35), (0.9, -0.3), (1.2, 0.4)],
            strict=True,
        ):
            k.move_to(regiao.get_center() + np.array([x * 0.9, y, 0]))
        oito = formula('8', conforme(48, 40), ERRO).next_to(
            regiao, conforme(RIGHT, DOWN), buff=0.8
        )
        conta = formula('3 + 5 = 8', conforme(48, 40))
        desenho = VGroup(regiao, nome, numeros, oito)
        fora = nota('8 não é ímpar: a soma saiu do conjunto', color=ERRO)
        # A frase entra no bloco desde já, para o encaixe na tela já reservar o lugar dela.
        contra = VGroup(
            rotulo_parte('Contraexemplo', ERRO), conta, desenho, fora
        ).arrange(DOWN, buff=0.35)
        no_espaco(contra, topo)
        legenda(
            self,
            'Agora o contraexemplo. Em outros conjuntos, a soma pode sair do conjunto. Pega os números ímpares.',
        )
        self.play(
            FadeIn(contra[0]), DrawBorderThenFill(regiao), FadeIn(nome), FadeIn(numeros)
        )
        legenda(self, '3 mais 5 dá 8...')
        self.play(Write(conta))
        seta = Arrow(
            VGroup(numeros[1], numeros[2]).get_center(),
            oito.get_center(),
            buff=0.3,
            color=ERRO,
        )
        legenda(self, '...e 8 não é ímpar.')
        self.play(
            numeros[1].animate.set_color(DESTAQUE),
            numeros[2].animate.set_color(DESTAQUE),
            GrowArrow(seta),
            FadeIn(oito),
        )
        legenda(
            self,
            'Já a soma de dois reais nunca sai dos reais. É isso que o axioma garante.',
        )
        self.play(FadeIn(fora))
        self.wait(2)
        limpar(self)


class ComutatividadeDaSoma(Parte):
    def construct(self):
        cab = cabecalho('Axiomas da soma')
        legenda(self, 'Próximo axioma: comutatividade.')
        self.play(FadeIn(cab, shift=0.2 * DOWN))

        # a + b vira b + a com as parcelas trocando de lugar.
        bloco = enunciado(
            'Comutatividade da soma',
            '\\text{para quaisquer } a, b \\in \\mathbb{R}',
            'a + b = b + a',
        )
        palavras = nota(
            conforme(
                'a ordem das parcelas não altera a soma',
                'a ordem das parcelas\nnão altera a soma',
            ),
            color=TEXTO,
        )
        topo = VGroup(bloco, palavras).arrange(DOWN, buff=0.3)
        caber(topo, largura_max=0.9)
        topo.next_to(cab, DOWN, buff=0.4)
        self.play(FadeIn(bloco[0]), FadeIn(bloco[1]))
        # Glifos da fórmula: a(0) +(1) b(2) =(3) b(4) +(5) a(6). O lado esquerdo é
        # escrito e as cópias do a e do b cruzam de lado (em arco) para formar b + a.
        g = bloco[2][0]
        legenda(self, 'Pra quaisquer a e b reais, a mais b...')
        self.play(Write(g[:3]))
        legenda(self, '...é igual a b mais a.')
        self.play(
            FadeIn(g[3]),
            TransformFromCopy(g[0], g[6], path_arc=-PI / 2),
            TransformFromCopy(g[2], g[4], path_arc=PI / 2),
            TransformFromCopy(g[1], g[5]),
            run_time=1.2,
        )
        legenda(self, 'Em palavras: a ordem das parcelas não altera a soma.')
        self.play(FadeIn(palavras))
        self.wait(1)

        # Exemplo: 2 + 9 e 9 + 2 como barras na mesma escala; o total é o mesmo.
        u = conforme(0.6, 0.3)

        def barra(partes):
            pecas = VGroup(
                *(
                    Rectangle(
                        width=n * u, height=0.45, stroke_width=2, stroke_color=FUNDO
                    ).set_fill(cor, 1)
                    for n, cor in partes
                )
            ).arrange(RIGHT, buff=0)
            rotulos = VGroup(
                *(
                    formula(str(n), conforme(32, 26), FUNDO).move_to(p)
                    for (n, _), p in zip(partes, pecas, strict=True)
                )
            )
            return VGroup(pecas, rotulos)

        b1 = barra([(2, PRIMARIA), (9, SECUNDARIA)])
        b2 = barra([(9, SECUNDARIA), (2, PRIMARIA)])
        e1 = formula('2 + 9 = 11', conforme(40, 32))
        e2 = formula('9 + 2 = 11', conforme(40, 32))
        linha1 = VGroup(b1, e1).arrange(RIGHT, buff=0.4)
        linha2 = VGroup(b2, e2).arrange(RIGHT, buff=0.4)
        if vertical():
            linha1.arrange(DOWN, buff=0.15)
            linha2.arrange(DOWN, buff=0.15)
        barras = VGroup(linha1, linha2).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        ilustracao = VGroup(rotulo_parte('Exemplo', SECUNDARIA), barras).arrange(
            DOWN, buff=0.35
        )
        no_espaco(ilustracao, topo)
        self.play(FadeIn(ilustracao[0]))
        legenda(self, 'Exemplo: 2 mais 9 dá 11...')
        self.play(FadeIn(b1, shift=0.2 * RIGHT), Write(e1))
        legenda(self, '...e 9 mais 2 também dá 11.')
        self.play(FadeIn(b2, shift=0.2 * RIGHT), Write(e2))
        self.wait(1.5)
        self.play(FadeOut(ilustracao))

        # Contraexemplo: meia e sapato; e a subtração.
        ordem_certa = linhas('meia, depois sapato', conforme(34, 28), CORRETO)
        ordem_errada = linhas('sapato, depois meia', conforme(34, 28), ERRO)
        meias = VGroup(ordem_certa, ordem_errada).arrange(DOWN, buff=0.3)
        sub = VGroup(formula('5 - 3 = 2'), formula('3 - 5 = -2', color=ERRO)).arrange(
            DOWN, buff=0.3
        )
        lados = VGroup(meias, sub).arrange(lado_a_lado(), buff=conforme(1.6, 0.6))
        contra = VGroup(rotulo_parte('Contraexemplo', ERRO), lados).arrange(
            DOWN, buff=0.35
        )
        no_espaco(contra, topo)
        legenda(
            self,
            'Agora, no dia a dia a ordem importa o tempo todo. Calçar a meia e depois o sapato...',
        )
        self.play(FadeIn(contra[0]), FadeIn(ordem_certa))
        legenda(
            self, '...não dá o mesmo resultado que calçar o sapato e depois a meia.'
        )
        self.play(FadeIn(ordem_errada))
        self.wait(0.6)
        legenda(self, 'E na própria matemática: 5 menos 3 dá 2...')
        self.play(FadeIn(sub[0]))
        legenda(self, '...mas 3 menos 5 dá menos 2.')
        self.play(FadeIn(sub[1]))
        self.wait(1)
        especial = nota(
            'a comutatividade é uma propriedade\nespecial da soma', color=DESTAQUE
        )
        especial.move_to(palavras)
        legenda(
            self,
            'Ou seja, a comutatividade não é óbvia. É uma propriedade especial da soma.',
        )
        self.play(FadeOut(palavras), FadeIn(especial))
        self.wait(2)
        limpar(self)


class AssociatividadeDaSoma(Parte):
    def construct(self):
        cab = cabecalho('Axiomas da soma')
        legenda(self, 'Agora, associatividade.')
        self.play(FadeIn(cab, shift=0.2 * DOWN))

        bloco = enunciado(
            'Associatividade da soma',
            '\\text{para quaisquer } a, b, c \\in \\mathbb{R}',
            '(a + b) + c = a + (b + c)',
        )
        palavras = nota('a ordem é a mesma;\nmuda só o agrupamento', color=TEXTO)
        topo = VGroup(bloco, palavras).arrange(DOWN, buff=0.3)
        caber(topo, largura_max=0.9)
        topo.next_to(cab, DOWN, buff=0.4)
        self.play(FadeIn(bloco[0]), FadeIn(bloco[1]))
        # Só os parênteses se movem: o lado esquerdo vira o direito.
        antes = MathTex('(a + b) + c', font_size=bloco[2].font_size).move_to(bloco[2])
        depois = MathTex('a + (b + c)', font_size=bloco[2].font_size).move_to(bloco[2])
        legenda(self, 'Pra quaisquer a, b e c reais: a mais b, e depois mais c...')
        self.play(Write(antes))
        legenda(self, '...é igual a a mais o resultado de b mais c.')
        self.play(TransformMatchingShapes(antes, depois, path_arc=PI / 3))
        self.play(FadeOut(depois), FadeIn(bloco[2]))
        legenda(
            self,
            'Quando a gente soma três números, o agrupamento não altera o resultado. Repara que a ordem dos números é a mesma dos dois lados. O que muda é qual soma a gente faz primeiro.',
        )
        self.play(FadeIn(palavras))
        self.wait(1)

        def contas(linhas_tex, cor=TEXTO):
            return VGroup(
                *(formula(t, conforme(44, 36), cor) for t in linhas_tex)
            ).arrange(DOWN, buff=0.25)

        ex1 = contas(['(1 + 7) + 3', '= 8 + 3', '= 11'])
        ex2 = contas(['1 + (7 + 3)', '= 1 + 10', '= 11'])
        exs = VGroup(ex1, ex2).arrange(RIGHT, buff=conforme(2.0, 0.6), aligned_edge=UP)
        ilustracao = VGroup(rotulo_parte('Exemplo', SECUNDARIA), exs).arrange(
            DOWN, buff=0.35
        )
        no_espaco(ilustracao, topo)
        legenda(
            self,
            'Exemplo: 1 mais 7 dá 8, mais 3, 11. E 7 mais 3 dá 10, mais 1, também 11.',
        )
        self.play(FadeIn(ilustracao[0]))
        for a, b in zip(ex1, ex2, strict=True):
            self.play(FadeIn(a), FadeIn(b), run_time=0.7)
        self.play(
            ex1[-1].animate.set_color(CORRETO), ex2[-1].animate.set_color(CORRETO)
        )
        self.wait(1)
        self.play(FadeOut(ilustracao))

        cx1 = contas(['(10 - 5) - 2', '= 5 - 2', '= 3'])
        cx2 = contas(['10 - (5 - 2)', '= 10 - 3', '= 7'])
        cxs = VGroup(cx1, cx2).arrange(RIGHT, buff=conforme(2.0, 0.6), aligned_edge=UP)
        contra = VGroup(rotulo_parte('Contraexemplo', ERRO), cxs).arrange(
            DOWN, buff=0.35
        )
        no_espaco(contra, topo)
        legenda(
            self,
            'Contraexemplo, de novo a subtração: 10 menos 5 dá 5, menos 2, dá 3. Mas 5 menos 2 dá 3, e 10 menos 3 dá 7.',
        )
        self.play(FadeIn(contra[0]))
        for a, b in zip(cx1, cx2, strict=True):
            self.play(FadeIn(a), FadeIn(b), run_time=0.7)
        self.play(cx1[-1].animate.set_color(ERRO), cx2[-1].animate.set_color(ERRO))
        self.wait(1.5)
        self.play(FadeOut(contra), FadeOut(topo))

        # Não confunda: comutatividade é ordem, associatividade é agrupamento.
        pares = VGroup(
            VGroup(
                linhas('comutatividade', conforme(40, 32), PRIMARIA),
                linhas('ordem', conforme(40, 32), TEXTO),
            ),
            VGroup(
                linhas('associatividade', conforme(40, 32), SECUNDARIA),
                linhas('agrupamento', conforme(40, 32), TEXTO),
            ),
        )
        for p in pares:
            p.arrange(DOWN, buff=0.3)
        pares.arrange(lado_a_lado(), buff=conforme(2.0, 0.9))
        sem = VGroup(
            formula('1 + 7 + 3'), nota('pode ser escrito sem parênteses')
        ).arrange(DOWN, buff=0.2)
        fim = VGroup(pares, sem).arrange(DOWN, buff=0.9)
        no_espaco(fim, cab)
        legenda(self, 'Não confunde: comutatividade fala de ordem...')
        self.play(FadeIn(pares[0], shift=0.2 * UP))
        legenda(self, '...e associatividade fala de agrupamento.')
        self.play(FadeIn(pares[1], shift=0.2 * UP))
        legenda(
            self,
            'É a associatividade que deixa a gente escrever 1 mais 7 mais 3 sem parênteses. Com a subtração, os parênteses fazem diferença.',
        )
        self.play(FadeIn(sem))
        self.wait(2)
        limpar(self)


class NeutroEOposto(Parte):
    def construct(self):
        cab = cabecalho('Axiomas da soma')
        legenda(self, 'Agora, o elemento neutro.')
        self.play(FadeIn(cab, shift=0.2 * DOWN))

        # Elemento neutro: somar zero não muda nada.
        bloco = enunciado(
            'Existência do elemento neutro da soma',
            # No 9:16 o quantificador quebra em duas linhas (\\\\ dentro do align* do MathTex).
            '\\text{existe } 0 \\in \\mathbb{R} \\text{ tal que,}'
            + conforme(' ', ' \\\\ ')
            + '\\text{para todo } a \\in \\mathbb{R},',
            'a + 0 = a',
        )
        caber(bloco, largura_max=0.9)
        ilustracao = formula('9 + 0 = 9', conforme(56, 44), SECUNDARIA)
        verbo = nota('o axioma não define o zero:\nafirma que ele existe')
        tudo = VGroup(bloco, ilustracao, verbo).arrange(DOWN, buff=0.5)
        no_espaco(tudo, cab)
        legenda(
            self,
            'Existe um número real, que a gente indica por zero, tal que, pra todo a real...',
        )
        self.play(FadeIn(bloco[0]), FadeIn(bloco[1]))
        legenda(
            self,
            '...a mais zero é igual a a. Somar zero não muda nada, por isso o zero é o elemento neutro da soma.',
        )
        self.play(Write(bloco[2]))
        legenda(self, 'Por exemplo, 9 mais 0 dá 9.')
        self.play(FadeIn(ilustracao, shift=0.2 * UP))
        legenda(
            self,
            'E repara no verbo: o axioma não define o zero. Ele afirma que existe um número com essa propriedade.',
        )
        self.play(FadeIn(verbo))
        self.wait(2)
        self.play(FadeOut(tudo))

        # Oposto: todo número tem um parceiro que, somado a ele, dá zero.
        bloco = enunciado(
            'Existência do oposto',
            '\\text{para todo } a \\in \\mathbb{R} \\text{ existe } -a',
            'a + (-a) = 0',
        )
        caber(bloco, largura_max=0.9)
        bloco.next_to(cab, DOWN, buff=0.4)
        legenda(
            self,
            'Próximo: existência do oposto. Pra todo a real, existe um número real, indicado por menos a...',
        )
        self.play(FadeIn(bloco[0]), FadeIn(bloco[1]))
        legenda(
            self,
            '...tal que a mais menos a dá zero. Todo número tem um parceiro que, somado a ele, dá zero. Esse parceiro é o oposto de a.',
        )
        self.play(Write(bloco[2]))

        extremo = conforme(6, 6)
        linha = reta(-extremo, extremo, largura=0.9, font_size=conforme(30, 22))
        no_espaco(linha, bloco)
        linha.shift(0.3 * DOWN)
        cinco = Dot(linha.n2p(5), color=PRIMARIA, radius=0.1)
        menos = Dot(linha.n2p(-5), color=ERRO, radius=0.1)
        ida = CurvedArrow(linha.n2p(0), linha.n2p(5), angle=-PI / 3, color=PRIMARIA)
        volta = CurvedArrow(linha.n2p(5), linha.n2p(0), angle=-PI / 3, color=ERRO)
        r_ida = formula('+5', conforme(36, 28), PRIMARIA).next_to(ida, UP, buff=0.05)
        r_volta = formula('-5', conforme(36, 28), ERRO).next_to(volta, DOWN, buff=0.3)
        legenda(self, 'Exemplo: o oposto de 5 é menos 5...')
        self.play(Create(linha))
        self.play(Create(ida), FadeIn(r_ida), FadeIn(cinco))
        self.play(Create(volta), FadeIn(r_volta))
        conta = formula('5 + (-5) = 0', conforme(48, 40))
        conta.next_to(linha, DOWN, buff=1.0)
        legenda(self, '...porque 5 mais menos 5 dá zero. E o oposto de menos 5 é 5.')
        self.play(Write(conta), FadeIn(menos))
        self.wait(1.5)
        self.play(FadeOut(VGroup(ida, volta, r_ida, r_volta, conta, cinco, menos)))

        # Contraexemplo: só com os naturais, o 5 não tem oposto.
        lado_esq = linha.n2p(-extremo)
        cobre = Rectangle(
            width=linha.n2p(0)[0] - lado_esq[0] + 0.3,
            height=1.2,
            stroke_width=0,
        ).set_fill(FUNDO, 1)
        cobre.move_to(linha.n2p(0), aligned_edge=RIGHT).shift(0.12 * LEFT)
        so_n = formula('\\mathbb{N}', conforme(48, 40), SECUNDARIA).next_to(
            linha.n2p(2), UP, buff=0.6
        )
        legenda(self, 'Contraexemplo: nos naturais, o 5 não tem oposto.')
        self.play(FadeIn(cobre), FadeIn(so_n), FadeIn(cinco))
        procura = nota('nenhum natural somado a 5 dá zero', color=ERRO)
        procura.next_to(linha, DOWN, buff=0.9)
        legenda(self, 'Não existe nenhum natural que somado a 5 dê zero.')
        self.play(FadeIn(procura), Indicate(cinco, color=ERRO))
        self.wait(1)
        so_z = formula('\\mathbb{Z}', conforme(48, 40), TERCIARIA).move_to(so_n)
        acha = nota(
            'o axioma falha nos naturais\ne passa a valer nos inteiros', color=CORRETO
        ).move_to(procura)
        legenda(
            self,
            'É exatamente esse axioma que falha nos naturais e passa a valer nos inteiros.',
        )
        self.play(
            FadeOut(cobre),
            Transform(so_n, so_z),
            FadeIn(menos),
            Transform(procura, acha),
        )
        self.wait(1.5)
        self.play(FadeOut(VGroup(linha, cinco, menos, so_n, procura, bloco)))

        # Aviso sobre os nomes: oposto (soma) e inverso (multiplicação).
        nomes = VGroup(
            VGroup(
                linhas('oposto', conforme(44, 36), PRIMARIA),
                nota('da soma'),
                formula('-a', conforme(56, 44)),
            ).arrange(DOWN, buff=0.25),
            VGroup(
                linhas('inverso', conforme(44, 36), SECUNDARIA),
                nota('da multiplicação'),
                formula('\\frac{1}{a}', conforme(56, 44)),
            ).arrange(DOWN, buff=0.25),
        ).arrange(RIGHT, buff=conforme(2.5, 1.0), aligned_edge=UP)
        diferentes = linhas('são coisas diferentes', conforme(36, 30), DESTAQUE)
        tudo = VGroup(nomes, diferentes).arrange(DOWN, buff=0.7)
        no_espaco(tudo, cab)
        legenda(
            self, 'Um aviso sobre os nomes: aqui, oposto é sempre o da soma, o menos a.'
        )
        self.play(FadeIn(nomes[0], shift=0.2 * UP))
        legenda(self, 'Daqui a pouco vem o inverso, que é o da multiplicação.')
        self.play(FadeIn(nomes[1], shift=0.2 * UP))
        legenda(
            self,
            'São coisas diferentes, e a gente vai manter esses dois nomes até o fim.',
        )
        self.play(FadeIn(diferentes))
        self.wait(2)
        limpar(self)


class Subtracao(Parte):
    def construct(self):
        cab = cabecalho('Subtração')
        legenda(
            self, 'E a subtração? Ela não ganha axiomas próprios. Ela é uma definição.'
        )
        self.play(FadeIn(cab, shift=0.2 * DOWN))

        bloco = enunciado(
            '',
            '\\text{para quaisquer } a, b \\in \\mathbb{R}',
            'a - b = a + (-b)',
            tipo='Definição.',
        )
        palavras = nota('subtrair b é somar o oposto de b', color=TEXTO)
        ilustracao = formula('3 - 5 = 3 + (-5) = -2', conforme(52, 40), SECUNDARIA)
        tudo = VGroup(bloco, palavras, ilustracao).arrange(DOWN, buff=0.4)
        no_espaco(tudo, cab)
        self.play(FadeIn(bloco[0]), FadeIn(bloco[1]))
        legenda(self, 'Pra quaisquer a e b reais, a menos b é igual a a mais menos b.')
        self.play(Write(bloco[2]))
        legenda(self, 'Ou seja, subtrair b é somar o oposto de b.')
        self.play(FadeIn(palavras))
        legenda(self, 'Exemplo: 3 menos 5 é 3 mais menos 5, que dá menos 2.')
        self.play(Write(ilustracao))
        self.wait(2)
        self.play(FadeOut(tudo))

        # A subtração não herda as propriedades da soma.
        nao = linhas('não é comutativa nem associativa', conforme(40, 32), ERRO)
        lembretes = VGroup(
            formula('5 - 3 \\neq 3 - 5', conforme(48, 38)),
            formula('(10 - 5) - 2 \\neq 10 - (5 - 2)', conforme(48, 38)),
        ).arrange(DOWN, buff=0.35)
        tudo = VGroup(nao, lembretes).arrange(DOWN, buff=0.6)
        no_espaco(tudo, cab)
        legenda(
            self,
            'E aqui mora um erro muito comum: achar que a subtração tem as mesmas propriedades da soma. Ela não tem.',
        )
        self.play(FadeIn(nao))
        legenda(
            self,
            'A gente já viu que 5 menos 3 é diferente de 3 menos 5, e que os parênteses mudam o resultado. A subtração não é comutativa nem associativa.',
        )
        self.play(LaggedStart(*(FadeIn(lb) for lb in lembretes), lag_ratio=0.4))
        self.wait(1.5)
        self.play(FadeOut(tudo))

        # O truque: reescrever como soma do oposto e usar as regras da soma.
        truque = linhas(
            'mas sempre dá para transformá-la numa soma', conforme(36, 30), DESTAQUE
        )
        passos = [
            '10 - 5 - 2',
            '10 + (-5) + (-2)',
            '10 + (-7)',
            '3',
        ]
        tamanho = conforme(64, 48)
        atual = formula(passos[0], tamanho)
        tudo = VGroup(truque, atual).arrange(DOWN, buff=0.8)
        no_espaco(tudo, cab)
        legenda(
            self,
            'O truque é que, reescrevendo a subtração como soma do oposto, a gente volta a poder usar todas as regras da soma.',
        )
        self.play(FadeIn(truque))
        legenda(self, 'Olha: 10 menos 5 menos 2...')
        self.play(Write(atual))
        legenda(
            self,
            '...vira 10 mais menos 5 mais menos 2. Agora são só somas: dá pra trocar a ordem e agrupar como quiser. Menos 5 com menos 2 dá menos 7, e 10 mais menos 7 dá 3.',
        )
        for p in passos[1:]:
            novo = formula(p, tamanho).move_to(atual)
            self.wait(0.6)
            self.play(TransformMatchingShapes(atual, novo))
            atual = novo
        legenda(
            self,
            'Por isso muita gente prefere pensar no menos 5 como "somar menos cinco". É um ótimo hábito pra evitar sinal trocado.',
        )
        self.play(atual.animate.set_color(CORRETO))
        self.wait(2)
        limpar(self)


# ---------------------------------------------------------------------------
# Axiomas da multiplicação
# ---------------------------------------------------------------------------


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


class AxiomasDaMultiplicacao(Parte):
    def construct(self):
        cab = cabecalho('Axiomas da multiplicação')
        legenda(self, 'Agora, os axiomas da multiplicação.')
        self.play(FadeIn(cab, shift=0.2 * DOWN))

        # Notação: ponto ou ×, nunca a letra x; 3x = 3·x, mas 32 não é 3·2.
        notacao = VGroup(
            VGroup(formula('a \\cdot b'), nota('ou'), formula('a \\times b')).arrange(
                RIGHT, buff=0.3
            ),
            nota('nunca a letra x, que vai ser usada como variável'),
            formula('3x = 3 \\cdot x', color=SECUNDARIA),
            VGroup(
                formula('32', color=ERRO),
                nota('é trinta e dois, e não'),
                formula('3 \\cdot 2', color=ERRO),
            ).arrange(RIGHT, buff=0.25),
        ).arrange(DOWN, buff=0.45)
        no_espaco(notacao, cab)
        falas = [
            'Pra indicar a multiplicação, a gente vai usar o ponto ou o sinal de vezes.',
            'Nunca a letra x, que vai ser usada como variável.',
            'Quando um número multiplica uma letra, também é comum só colar os dois: 3x quer dizer 3 vezes x.',
            'Mas entre dois números isso não vale: 32 é trinta e dois, não 3 vezes 2.',
        ]
        for parte, fala in zip(notacao, falas, strict=True):
            legenda(self, fala)
            self.play(FadeIn(parte, shift=0.2 * UP))
            self.wait(0.6)
        self.wait(1)
        self.play(FadeOut(notacao))

        # Tabela: os axiomas da soma (já vistos) e, ao lado, os "parentes" da multiplicação.
        tam = conforme(40, 28)
        soma = [
            'a + b = c',
            'a + b = b + a',
            '(a + b) + c = a + (b + c)',
            'a + 0 = a',
            'a + (-a) = 0',
        ]
        mult = [
            'a \\cdot b = c',
            'a \\cdot b = b \\cdot a',
            '(a \\cdot b) \\cdot c = a \\cdot (b \\cdot c)',
            'a \\cdot 1 = a',
            'a \\cdot \\tfrac{1}{a} = 1',
        ]
        titulos = VGroup(
            linhas('Soma', conforme(34, 28), TEXTO_SUAVE),
            linhas('Multiplicação', conforme(34, 28), PRIMARIA),
        )
        col_soma = VGroup(*(formula(t, tam, TEXTO_SUAVE) for t in soma))
        col_mult = VGroup(*(formula(t, tam) for t in mult))
        # Empilha a multiplicação e põe cada fórmula da soma na mesma altura da sua
        # parceira; as duas colunas ficam uma de cada lado do centro.
        col_mult.arrange(DOWN, buff=conforme(0.25, 0.2))
        for s, m in zip(col_soma, col_mult, strict=True):
            s.set_y(m.get_y())
        col_soma.set_x(0).align_to([-0.35, 0, 0], RIGHT)
        col_mult.set_x(0).align_to([0.35, 0, 0], LEFT)
        for s in col_soma:
            s.set_x(col_soma.get_center()[0])
        for m in col_mult:
            m.set_x(col_mult.get_center()[0])
        titulos[0].next_to(col_soma, UP, buff=0.3)
        titulos[1].next_to(col_mult, UP, buff=0.3).match_y(titulos[0])
        tabela = VGroup(titulos, col_soma, col_mult)
        caber(tabela, largura_max=0.95, altura_max=0.45)
        tabela.next_to(cab, DOWN, buff=0.35)

        legenda(
            self, 'Os axiomas da multiplicação são parentes próximos dos da soma...'
        )
        self.play(FadeIn(titulos[0]), FadeIn(col_soma))
        legenda(
            self,
            '...existência e unicidade, comutatividade, associatividade, elemento neutro e um parceiro que desfaz a operação.',
        )
        self.play(FadeIn(titulos[1]))

        # Para cada linha: o axioma da multiplicação aparece e, embaixo, o
        # nome, o exemplo e (quando houver) o contraexemplo do artigo.
        paineis = [
            ('Existência e unicidade do produto', ['4 \\cdot 3 = 12'], [], None),
            (
                'Comutatividade da multiplicação',
                ['2 \\cdot 3 = 6', '3 \\cdot 2 = 6'],
                ['6 \\div 3 = 2', '3 \\div 6 = \\frac{1}{2}'],
                None,
            ),
            (
                'Associatividade da multiplicação',
                [
                    '(5 \\cdot 4) \\cdot 3 = 20 \\cdot 3 = 60',
                    '5 \\cdot (4 \\cdot 3) = 5 \\cdot 12 = 60',
                ],
                [
                    '(16 \\div 4) \\div 2 = 4 \\div 2 = 2',
                    '16 \\div (4 \\div 2) = 16 \\div 2 = 8',
                ],
                None,
            ),
            (
                'Existência do elemento neutro da multiplicação',
                ['7 \\cdot 1 = 7'],
                [],
                (
                    '1 \\neq 0',
                    'sem isso, um conjunto só com o zero\nsatisfaria todos os axiomas',
                ),
            ),
            (
                'Existência do inverso',
                [
                    '4 \\cdot \\frac{1}{4} = 1',
                    '\\text{o inverso de } \\tfrac{2}{3} \\text{ é } \\tfrac{3}{2}',
                ],
                [],
                (
                    'a \\neq 0',
                    'nos inteiros, 2 não tem inverso: o axioma\nfalha nos inteiros e passa a valer nos racionais',
                ),
            ),
        ]
        anterior = None
        falas = [
            'Existência e unicidade do produto: o produto de dois reais sempre existe, é real e é um só. 4 vezes 3 dá 12.',
            'Comutatividade: a ordem dos fatores não altera o produto. 2 vezes 3 dá 6, e 3 vezes 2 também. O contraexemplo é a divisão: 6 dividido por 3 dá 2, mas 3 dividido por 6 dá meio.',
            'Associatividade: ao multiplicar três números, o agrupamento não altera o produto. 5 vezes 4 é 20, vezes 3, 60. E 4 vezes 3 é 12, vezes 5, também 60. Mas na divisão: 16 dividido por 4 é 4, dividido por 2, dá 2. E 4 dividido por 2 é 2, e 16 dividido por 2 dá 8.',
            'Elemento neutro: multiplicar por 1 não muda nada. 7 vezes 1 dá 7. E o detalhe "1 diferente de 0" tá ali de propósito: sem ele, um conjunto só com o zero satisfaria todos os axiomas, e isso não teria graça nenhuma.',
            'E o inverso: todo número diferente de zero tem um parceiro que, multiplicado por ele, dá 1. O inverso de 4 é um quarto, o de dois terços é três meios. Nos inteiros, o 2 não tem inverso: esse axioma falha nos inteiros e passa a valer nos racionais, do mesmo jeito que o oposto falhava nos naturais. E a restrição "a diferente de zero" não tá ali por acaso. Já já a gente entende por quê.',
        ]
        for m, (nome, exemplos, contras, detalhe), fala in zip(
            col_mult, paineis, falas, strict=True
        ):
            partes = [linhas(nome, conforme(34, 28), PRIMARIA)]
            ex = VGroup(*(formula(t, conforme(40, 30), SECUNDARIA) for t in exemplos))
            ex.arrange(DOWN, buff=0.2)
            partes.append(
                VGroup(rotulo_parte('Exemplo', SECUNDARIA), ex).arrange(DOWN, buff=0.2)
            )
            if contras:
                cx = VGroup(*(formula(t, conforme(40, 30), ERRO) for t in contras))
                cx.arrange(DOWN, buff=0.2)
                partes.append(
                    VGroup(rotulo_parte('Contraexemplo (divisão)', ERRO), cx).arrange(
                        DOWN, buff=0.2
                    )
                )
            if detalhe:
                tex, texto = detalhe
                partes.append(
                    VGroup(
                        formula(tex, conforme(44, 34), DESTAQUE), nota(texto)
                    ).arrange(DOWN, buff=0.15)
                )
            painel = VGroup(*partes)
            if len(partes) > 2 and not vertical():
                corpo = VGroup(*partes[1:]).arrange(RIGHT, buff=1.0, aligned_edge=UP)
                painel = VGroup(partes[0], corpo).arrange(DOWN, buff=0.35)
            else:
                painel.arrange(DOWN, buff=0.3)
            no_espaco(painel, tabela, buff=0.35)
            caixa = SurroundingRectangle(
                m, color=DESTAQUE, buff=0.08, corner_radius=0.05
            )
            animacoes = [Write(m), Create(caixa), FadeIn(painel, shift=0.2 * UP)]
            if anterior:
                self.play(FadeOut(anterior[0]), FadeOut(anterior[1]), run_time=0.5)
            legenda(self, fala)
            self.play(*animacoes)
            self.wait(2.5)
            anterior = (painel, caixa)
        self.play(FadeOut(anterior[0]), FadeOut(anterior[1]))
        self.wait(1)
        limpar(self)


class Distributividade(Parte):
    def construct(self):
        cab = cabecalho('Distributividade')
        legenda(
            self,
            'E agora, a novidade: um axioma que liga a soma e a multiplicação. A distributividade.',
        )
        self.play(FadeIn(cab, shift=0.2 * DOWN))

        bloco = enunciado(
            '',
            '\\text{para quaisquer } a, b, c \\in \\mathbb{R}',
            'a \\cdot (b + c) = a \\cdot b + a \\cdot c',
        )
        # Espaço para as setas do "chuveirinho", que passam por cima da fórmula.
        bloco[:2].shift(0.45 * UP)
        palavras = nota(
            'multiplicar um número por uma soma é multiplicar\npor cada parcela e somar os resultados',
            color=TEXTO,
        )
        topo = VGroup(bloco, palavras).arrange(DOWN, buff=0.3)
        caber(topo, largura_max=0.92)
        topo.next_to(cab, DOWN, buff=0.4)
        self.play(FadeIn(bloco[0]), FadeIn(bloco[1]))
        legenda(
            self,
            'Pra quaisquer a, b e c reais, a vezes b mais c é igual a a vezes b, mais a vezes c.',
        )
        self.play(Write(bloco[2]))
        # O "chuveirinho": do a saem duas setas, uma para o b e outra para o c.
        # Glifos: a(0) ·(1) ((2) b(3) +(4) c(5) )(6) ...
        g = bloco[2][0]
        chuveiro = VGroup(
            CurvedArrow(
                g[0].get_top() + 0.05 * UP,
                g[3].get_top() + 0.05 * UP,
                angle=-PI / 2,
                color=DESTAQUE,
            ),
            CurvedArrow(
                g[0].get_top() + 0.05 * UP,
                g[5].get_top() + 0.05 * UP,
                angle=-PI / 2,
                color=DESTAQUE,
            ),
        )
        legenda(self, 'Multiplicar um número por uma soma...')
        self.play(Create(chuveiro[0]), Create(chuveiro[1]))
        legenda(
            self, '...é o mesmo que multiplicar por cada parcela e somar os resultados.'
        )
        self.play(FadeIn(palavras))
        self.wait(1.5)

        # Exemplo como área: o retângulo 3 x 7 é o mesmo que 3 x 2 ao lado de 3 x 5.
        u = conforme(0.5, 0.36)
        grade = VGroup(
            *(
                Square(u, stroke_width=2, stroke_color=FUNDO)
                .set_fill(PRIMARIA if j < 2 else SECUNDARIA, 0.9)
                .move_to([j * u, -i * u, 0])
                for i in range(3)
                for j in range(7)
            )
        )
        esquerda = VGroup(*(q for k, q in enumerate(grade) if k % 7 < 2))
        direita = VGroup(*(q for k, q in enumerate(grade) if k % 7 >= 2))
        t = conforme(36, 30)
        tres = formula('3', t).next_to(grade, LEFT, buff=0.15)
        dois = formula('2', t, PRIMARIA).next_to(esquerda, UP, buff=0.15)
        cinco = formula('5', t, SECUNDARIA).next_to(direita, UP, buff=0.15)
        figura = VGroup(grade, tres, dois, cinco)
        contas = VGroup(
            formula('3 \\cdot (2 + 5) = 3 \\cdot 7 = 21', conforme(40, 30)),
            formula('3 \\cdot 2 + 3 \\cdot 5 = 6 + 15 = 21', conforme(40, 30)),
        ).arrange(DOWN, buff=0.3)
        ilustracao = VGroup(figura, contas).arrange(
            lado_a_lado(), buff=conforme(1.0, 0.5)
        )
        no_espaco(ilustracao, topo)
        legenda(self, 'Exemplo.')
        self.play(
            FadeIn(grade, lag_ratio=0.02), FadeIn(tres), FadeIn(dois), FadeIn(cinco)
        )
        legenda(self, '3 vezes, 2 mais 5, é 3 vezes 7: 21.')
        self.play(Write(contas[0]))
        legenda(self, 'E 3 vezes 2, mais 3 vezes 5...')
        self.play(
            direita.animate.shift(0.25 * RIGHT), cinco.animate.shift(0.25 * RIGHT)
        )
        legenda(self, '...dá 6 mais 15: também 21.')
        self.play(Write(contas[1]))
        self.wait(2)
        self.play(FadeOut(ilustracao))

        # O único axioma que mistura as duas operações; e o contraexemplo.
        poderoso = nota(
            'o único axioma que mistura as duas operações:\nestá por trás do "chuveirinho" e de toda fatoração',
            color=DESTAQUE,
        )
        contra = VGroup(
            rotulo_parte('Contraexemplo', ERRO),
            nota('a soma não distribui sobre a multiplicação'),
            VGroup(
                formula('2 + (3 \\cdot 4) = 14', conforme(40, 30)),
                formula('(2 + 3) \\cdot (2 + 4) = 30', conforme(40, 30), ERRO),
            ).arrange(DOWN, buff=0.25),
        ).arrange(DOWN, buff=0.3)
        resto = VGroup(poderoso, contra).arrange(DOWN, buff=0.7)
        no_espaco(resto, bloco)
        legenda(
            self,
            'Esse é o único axioma que mistura as duas operações, e por isso é o mais poderoso. É ele que tá por trás do chuveirinho e de toda fatoração que você já fez.',
        )
        self.play(FadeOut(palavras), FadeOut(chuveiro), FadeIn(poderoso))
        self.wait(1.5)
        legenda(self, 'Contraexemplo: a soma não distribui sobre a multiplicação.')
        self.play(FadeIn(contra[0]), FadeIn(contra[1]))
        legenda(
            self,
            'Se distribuísse, 2 mais 3 vezes 4 seria igual a 2 mais 3, vezes 2 mais 4.',
        )
        self.play(FadeIn(contra[2][0]))
        legenda(self, 'Mas o lado esquerdo dá 14, e o direito dá 30.')
        self.play(FadeIn(contra[2][1]))
        self.wait(2)
        limpar(self)


class Divisao(Parte):
    def construct(self):
        cab = cabecalho('Divisão')
        legenda(self, 'Assim como a subtração, a divisão é uma definição.')
        self.play(FadeIn(cab, shift=0.2 * DOWN))

        bloco = enunciado(
            '',
            '\\text{para quaisquer } a, b \\in \\mathbb{R} \\text{ com } b \\neq 0',
            '\\frac{a}{b} = a \\cdot \\frac{1}{b}',
            tipo='Definição.',
        )
        palavras = nota('dividir por b é multiplicar pelo inverso de b', color=TEXTO)
        ilustracao = formula(
            '\\frac{12}{4} = 12 \\cdot \\frac{1}{4} = 3', conforme(56, 44), SECUNDARIA
        )
        nao = nota('também não é comutativa nem associativa', color=ERRO)
        tudo = VGroup(bloco, palavras, ilustracao, nao).arrange(DOWN, buff=0.45)
        no_espaco(tudo, cab)
        self.play(FadeIn(bloco[0]), FadeIn(bloco[1]))
        legenda(
            self,
            'Pra quaisquer a e b reais, com b diferente de zero, a sobre b é a vezes um sobre b.',
        )
        self.play(Write(bloco[2]))
        legenda(self, 'Dividir por b é multiplicar pelo inverso de b.')
        self.play(FadeIn(palavras))
        legenda(self, '12 sobre 4 é 12 vezes um quarto, que dá 3.')
        self.play(Write(ilustracao))
        self.wait(1)
        legenda(
            self,
            'E, igual à subtração, a divisão não é comutativa nem associativa. Mas, reescrita como multiplicação pelo inverso, ela volta a poder usar as regras da multiplicação.',
        )
        self.play(FadeIn(nao))
        self.wait(2)
        limpar(self)


class DivisaoPorZero(Parte):
    def construct(self):
        cab = cabecalho('Por que não se divide por zero?')
        legenda(self, 'E chegamos nela: por que não se divide por zero?')
        self.play(FadeIn(cab, shift=0.2 * DOWN))

        # Brahmagupta errou: 0 ÷ 0 = 0.
        brahma = VGroup(
            linhas('Brahmagupta', conforme(40, 34), PRIMARIA),
            formula('0 \\div 0 = 0', conforme(64, 52)),
        ).arrange(DOWN, buff=0.3)
        no_espaco(brahma, cab)
        legenda(
            self,
            'Lembra do Brahmagupta? Ele tentou dar uma regra pra divisão por zero e disse que zero dividido por zero dá zero.',
        )
        self.play(FadeIn(brahma[0]), Write(brahma[1]))
        legenda(
            self,
            'Errou. E os matemáticos levaram séculos pra entender direito o porquê. Com os axiomas na mão, você vai entender em poucas linhas.',
        )
        self.play(riscar(brahma[1]))
        self.wait(1)
        limpar(self)
        self.add(cab)

        # Teorema: a · 0 = 0, só com axiomas.
        teorema = enunciado(
            '',
            '\\text{para todo } a \\in \\mathbb{R}',
            'a \\cdot 0 = 0',
            tipo='Teorema.',
        )
        caber(teorema, largura_max=0.9)
        teorema.next_to(cab, DOWN, buff=0.3)
        legenda(self, 'Primeiro, um teorema: pra todo a real, a vezes zero dá zero.')
        self.play(FadeIn(teorema[0]), FadeIn(teorema[1]), Write(teorema[2]))
        prova = passos_com_razao(
            [
                ('0 + 0 = 0', 'elemento neutro da soma'),
                ('a \\cdot 0 = a \\cdot (0 + 0)', None),
                ('a \\cdot 0 = a \\cdot 0 + a \\cdot 0', 'distributividade'),
                (
                    'a \\cdot 0 + (-(a \\cdot 0)) = a \\cdot 0 + a \\cdot 0 + (-(a \\cdot 0))',
                    'somar o oposto dos dois lados (unicidade da soma)',
                ),
                ('0 = a \\cdot 0', 'oposto e associatividade'),
            ],
            tamanho=conforme(38, 30),
        )
        no_espaco(prova, teorema, buff=0.35)
        falas = [
            'Pelo elemento neutro da soma, zero mais zero dá zero.',
            'Então a vezes zero é a vezes, zero mais zero.',
            'Pela distributividade, o lado direito vira a vezes zero mais a vezes zero.',
            'Agora soma o oposto de a vezes zero dos dois lados. A unicidade da soma garante que a igualdade se mantém.',
            'Do lado esquerdo, um número mais o seu oposto dá zero. Do lado direito, usando a associatividade, sobra a vezes zero mais zero, que é a vezes zero. Então zero é igual a a vezes zero.',
        ]
        for linha, fala in zip(prova, falas, strict=True):
            legenda(self, fala)
            self.play(FadeIn(linha, shift=0.2 * UP), run_time=0.8)
            self.wait(0.8)
        self.play(Circumscribe(prova[-1][0], color=CORRETO))
        sem_exemplo = nota(
            'nenhum exemplo foi usado: vale para todo número real', color=CORRETO
        )
        sem_exemplo.next_to(prova, DOWN, buff=0.3)
        legenda(
            self,
            'Repara que nenhum exemplo foi usado. A prova vale pra todo número real, porque só usou os axiomas.',
        )
        if sem_exemplo.get_bottom()[1] < borda(DOWN)[1]:
            sem_exemplo.move_to(teorema[:2])
            self.play(FadeOut(teorema[:2]), FadeIn(sem_exemplo))
        else:
            self.play(FadeIn(sem_exemplo))
        self.wait(2)
        self.play(FadeOut(VGroup(prova, sem_exemplo)), FadeOut(teorema))

        # Se o zero tivesse um inverso z: 0 · z = 1 e 0 · z = 0, então 1 = 0.
        t = conforme(60, 48)
        suponha = nota('suponha que o zero tivesse um inverso z')
        um = formula('0 \\cdot z = 1', t)
        zero = formula('0 \\cdot z = 0', t)
        pares = VGroup(
            VGroup(um, nota('definição de inverso')).arrange(DOWN, buff=0.15),
            VGroup(zero, nota('o teorema')).arrange(DOWN, buff=0.15),
        )
        pares.arrange(RIGHT, buff=conforme(1.5, 0.5))
        absurdo = formula('1 = 0', conforme(80, 64), ERRO)
        axioma = formula('1 \\neq 0', conforme(56, 44), DESTAQUE)
        axioma_txt = nota('exigido pelo axioma do elemento neutro')
        regra = VGroup(axioma, axioma_txt).arrange(DOWN, buff=0.15)
        conclusao = nota(
            'por isso a divisão por zero não está definida:\nela quebraria toda a aritmética',
            color=TEXTO,
        )
        tudo = VGroup(suponha, pares, absurdo, regra, conclusao).arrange(DOWN, buff=0.5)
        no_espaco(tudo, cab)
        legenda(
            self, 'Agora sim. Suponha que o zero tivesse um inverso, um número z...'
        )
        self.play(FadeIn(suponha))
        legenda(self, '...tal que zero vezes z dá 1.')
        self.play(FadeIn(pares[0]))
        legenda(
            self,
            'Mas a gente acabou de provar que qualquer número vezes zero dá zero. Então zero vezes z dá zero.',
        )
        self.play(FadeIn(pares[1]))
        legenda(self, 'Juntando as duas coisas: 1 igual a 0.')
        self.play(TransformFromCopy(VGroup(um, zero), absurdo))
        legenda(self, 'E o axioma do elemento neutro exige que 1 seja diferente de 0.')
        self.play(FadeIn(regra))
        self.play(Wiggle(absurdo), Flash(absurdo, color=ERRO))
        legenda(
            self,
            'Ou seja: se o zero tivesse inverso, os axiomas se contradiriam. Por isso o axioma do inverso exige a diferente de zero, e por isso a divisão por zero não tá definida. Não é capricho de professor: ela quebraria toda a aritmética.',
        )
        self.play(FadeIn(conclusao))
        self.wait(2.5)
        limpar(self)


class MenosComMenos(Parte):
    def construct(self):
        cab = cabecalho('Por que menos com menos dá mais?')
        legenda(
            self,
            'Hora de cumprir a promessa do começo: por que menos com menos dá mais?',
        )
        self.play(FadeIn(cab, shift=0.2 * DOWN))

        # Primeiro: multiplicar por -1 dá o oposto.
        alvo = formula('(-1) \\cdot a = -a', conforme(56, 44), DESTAQUE)
        prova = passos_com_razao(
            [
                ('a + (-1) \\cdot a', None),
                ('= 1 \\cdot a + (-1) \\cdot a', 'elemento neutro da multiplicação'),
                ('= (1 + (-1)) \\cdot a', 'distributividade (com a comutatividade)'),
                ('= 0 \\cdot a', 'oposto'),
                ('= 0', 'o teorema: qualquer número vezes zero dá zero'),
            ],
            tamanho=conforme(40, 32),
        )
        conclusao = nota('(-1)·a somado a a dá zero: é o oposto de a', color=TEXTO)
        tudo = VGroup(alvo, prova, conclusao).arrange(DOWN, buff=0.45)
        no_espaco(tudo, cab)
        legenda(
            self,
            'Primeiro, a gente mostra que menos 1 vezes a dá menos a. Ou seja, multiplicar por menos 1 dá o oposto.',
        )
        self.play(Write(alvo))
        falas = [
            'Pega a mais menos 1 vezes a.',
            'Pelo elemento neutro da multiplicação, a é 1 vezes a.',
            'Pela distributividade, junto com a comutatividade, isso vira 1 mais menos 1, tudo vezes a.',
            '1 mais menos 1 é zero, pelo oposto.',
            'E zero vezes a dá zero, pelo teorema que a gente acabou de provar.',
        ]
        for linha, fala in zip(prova, falas, strict=True):
            legenda(self, fala)
            self.play(FadeIn(linha, shift=0.2 * UP), run_time=0.8)
            self.wait(0.6)
        legenda(
            self,
            'Então menos 1 vezes a é um número que, somado a a, dá zero. Ou seja, é o oposto de a.',
        )
        self.play(FadeIn(conclusao))
        self.play(Circumscribe(alvo, color=DESTAQUE))
        self.wait(1.5)
        self.play(FadeOut(VGroup(prova, conclusao)))

        # Agora com a = -1.
        t = conforme(60, 46)
        passo1 = formula('(-1) \\cdot (-1) = -(-1)', t)
        quem = nota('o oposto de -1 é o número que somado a -1 dá zero: o 1')
        passo2 = formula('(-1) \\cdot (-1) = 1', conforme(72, 56), CORRETO)
        fortuna = linhas('dívida vezes dívida dá fortuna', conforme(40, 32), DESTAQUE)
        provado = nota('só que agora provado, em vez de decorado')
        desafio = VGroup(
            nota('desafio:'), formula('(-a) \\cdot (-b) = a \\cdot b', conforme(40, 32))
        ).arrange(RIGHT, buff=0.25)
        com_a = nota('com a = -1:')
        tudo = VGroup(com_a, passo1, quem, passo2, fortuna, provado, desafio).arrange(
            DOWN, buff=0.35
        )
        self.play(alvo.animate.next_to(cab, DOWN, buff=0.3))
        no_espaco(tudo, alvo)
        legenda(
            self,
            'Agora usa isso com a igual a menos 1: menos 1 vezes menos 1 é o oposto de menos 1.',
        )
        self.play(FadeIn(com_a), TransformFromCopy(alvo, passo1))
        legenda(
            self,
            'E quem é o oposto de menos 1? É o número que somado a menos 1 dá zero. Esse número é o 1.',
        )
        self.play(FadeIn(quem))
        legenda(self, 'Então menos 1 vezes menos 1 dá 1.')
        self.play(TransformFromCopy(passo1, passo2))
        self.wait(1)
        legenda(self, 'Dívida vezes dívida dá fortuna, como dizia Brahmagupta.')
        self.play(Write(fortuna))
        legenda(self, 'Só que agora a gente provou, em vez de decorar.')
        self.play(FadeIn(provado))
        self.wait(1)
        legenda(
            self,
            'Com o mesmo raciocínio dá pra mostrar que menos a vezes menos b é a vezes b, pra quaisquer a e b. Fica de desafio.',
        )
        self.play(FadeIn(desafio))
        self.wait(2.5)
        limpar(self)


# ---------------------------------------------------------------------------
# Igualdades e desigualdades
# ---------------------------------------------------------------------------


def balanca(esquerda, direita, cor=TEXTO_SUAVE):
    """Balança de dois pratos, nivelada, com um rótulo (MathTex) sobre cada prato."""
    # Pratos pendurados bem abaixo da haste e cordas abertas, para o rótulo caber
    # entre as cordas, em cima do prato, sem encostar nelas.
    xp, yp, meia = 2.0, -1.3, 0.9
    apoio = Triangle(color=cor, fill_opacity=1).scale(0.35)
    apoio.next_to(ORIGIN, DOWN, buff=0)
    haste = Line(xp * LEFT, xp * RIGHT, color=cor, stroke_width=6)
    pratos = VGroup(
        *(
            Line([x - meia, yp, 0], [x + meia, yp, 0], color=cor, stroke_width=6)
            for x in (-xp, xp)
        )
    )
    cordas = VGroup(
        *(
            VGroup(
                Line([x, 0, 0], [x - meia, yp, 0], color=cor, stroke_width=2),
                Line([x, 0, 0], [x + meia, yp, 0], color=cor, stroke_width=2),
            )
            for x in (-xp, xp)
        )
    )
    esquerda.next_to(pratos[0], UP, buff=0.1)
    direita.next_to(pratos[1], UP, buff=0.1)
    return VGroup(apoio, haste, pratos, cordas, esquerda, direita)


class PropriedadesDaIgualdade(Parte):
    def construct(self):
        cab = cabecalho('Propriedades da igualdade')
        legenda(
            self,
            'O sinal de igual parece a coisa mais simples da matemática, mas ele também tem regras.',
        )
        self.play(FadeIn(cab, shift=0.2 * DOWN))

        # As três regras da lógica que dizem o que é "ser igual".
        t = conforme(44, 34)
        regras = VGroup()
        for nome, tex in (
            ('Reflexiva', 'a = a'),
            ('Simétrica', '\\text{se } a = b, \\text{ então } b = a'),
            (
                'Transitiva',
                '\\text{se } a = b \\text{ e } b = c, \\text{ então } a = c',
            ),
        ):
            regras.add(
                VGroup(
                    linhas(nome, conforme(32, 28), PRIMARIA), formula(tex, t)
                ).arrange(conforme(RIGHT, DOWN), buff=0.4)
            )
        regras.arrange(DOWN, buff=0.45)
        if not vertical():
            for r in regras:
                r[1].align_to(regras[0][0].get_right() + 0.4 * RIGHT, LEFT)
                r[0].align_to(regras[0][0], LEFT)
        logica = nota('não são axiomas da aritmética: são regras da lógica')
        tudo = VGroup(regras, logica).arrange(DOWN, buff=0.6)
        no_espaco(tudo, cab)
        legenda(
            self,
            'Reflexiva: a é igual a a. Simétrica: se a é igual a b, então b é igual a a. Transitiva: se a é igual a b e b é igual a c, então a é igual a c.',
        )
        for r in regras:
            self.play(FadeIn(r[0]), Write(r[1]), run_time=0.9)
        legenda(
            self,
            'Essas três não são axiomas da aritmética. São regras da lógica, que dizem o que significa ser igual.',
        )
        self.play(FadeIn(logica))
        self.wait(1.5)
        self.play(FadeOut(tudo))

        # A mesma operação dos dois lados mantém a igualdade: a balança segue nivelada.
        prato_a = formula('a', t)
        prato_b = formula('b', t)
        bal = balanca(prato_a, prato_b)
        consequencias = VGroup(
            formula(
                '\\text{se } a = b, \\text{ então } a + c = b + c', conforme(40, 30)
            ),
            formula(
                '\\text{se } a = b, \\text{ então } a \\cdot c = b \\cdot c',
                conforme(40, 30),
            ),
        ).arrange(DOWN, buff=0.3)
        frase = nota(
            'a mesma operação dos dois lados:\na igualdade continua valendo',
            color=TEXTO,
        )
        tudo = VGroup(bal, consequencias, frase).arrange(DOWN, buff=0.5)
        no_espaco(tudo, cab)
        legenda(
            self,
            'E tem duas consequências da unicidade da soma e do produto, que são as mais usadas na prática.',
        )
        self.play(FadeIn(bal))
        mais_a = formula('a + c', t).move_to(prato_a, aligned_edge=DOWN)
        mais_b = formula('b + c', t).move_to(prato_b, aligned_edge=DOWN)
        legenda(self, 'Se a é igual a b, então a mais c é igual a b mais c...')
        self.play(Transform(prato_a, mais_a), Transform(prato_b, mais_b))
        self.play(FadeIn(consequencias[0]))
        legenda(self, '...e a vezes c é igual a b vezes c.')
        self.play(FadeIn(consequencias[1]))
        legenda(
            self,
            'Em palavras: se você faz a mesma operação dos dois lados de uma igualdade, ela continua valendo.',
        )
        self.play(FadeIn(frase))
        self.wait(1.5)
        self.play(FadeOut(tudo))

        # O "passa para o outro lado" é somar o oposto aos dois lados.
        mito = nota('"passa para o outro lado trocando o sinal"', color=TEXTO)
        passos = VGroup(
            formula('x + 5 = 12', t),
            MathTex('x + 5', '+ (-5)', '= 12', '+ (-5)', font_size=t),
            formula('x + 0 = 7', t),
            formula('x = 7', t, CORRETO),
        ).arrange(DOWN, buff=0.35)
        passos[1][1].set_color(DESTAQUE)
        passos[1][3].set_color(DESTAQUE)
        verdade = nota(
            'nada passou: somamos o oposto de 5 aos dois lados', color=DESTAQUE
        )
        tudo = VGroup(mito, passos, verdade).arrange(DOWN, buff=0.45)
        no_espaco(tudo, cab)
        legenda(
            self,
            'Agora, lembra do "passa pro outro lado trocando o sinal"? Vamos ver o que ele é de verdade.',
        )
        self.play(FadeIn(mito))
        self.play(riscar(mito))
        cruz = self.mobjects[-1]
        legenda(self, 'Resolvendo x mais 5 igual a 12...')
        self.play(Write(passos[0]))
        legenda(
            self,
            '...a gente soma menos 5 dos dois lados. Fica x mais zero igual a 7, ou seja, x igual a 7.',
        )
        for p in passos[1:]:
            self.play(FadeIn(p, shift=0.2 * DOWN), run_time=0.8)
        legenda(
            self,
            'Nada passou pra lugar nenhum. O que a gente fez foi somar o oposto de 5 aos dois lados.',
        )
        self.play(FadeIn(verdade))
        self.wait(1.5)
        self.play(FadeOut(VGroup(mito, passos, verdade, cruz)))

        # O "passa dividindo" é multiplicar pelo inverso dos dois lados.
        passos = VGroup(
            formula('3x = 12', t),
            MathTex(
                '\\tfrac{1}{3} \\cdot',
                '3x',
                '=',
                '\\tfrac{1}{3} \\cdot',
                '12',
                font_size=t,
            ),
            formula('x = 4', t, CORRETO),
        ).arrange(DOWN, buff=0.4)
        passos[1][0].set_color(DESTAQUE)
        passos[1][3].set_color(DESTAQUE)
        verdade = nota(
            '"passa dividindo": multiplicar os dois lados pelo inverso de 3',
            color=DESTAQUE,
        )
        tudo = VGroup(passos, verdade).arrange(DOWN, buff=0.5)
        no_espaco(tudo, cab)
        legenda(
            self,
            'O "passa dividindo" é a mesma coisa com a multiplicação. Pra resolver 3x igual a 12...',
        )
        self.play(Write(passos[0]))
        legenda(
            self,
            '...multiplica os dois lados pelo inverso de 3, e chega em x igual a 4.',
        )
        for p in passos[1:]:
            self.play(FadeIn(p, shift=0.2 * DOWN), run_time=0.8)
        legenda(
            self,
            'Os atalhos funcionam, mas saber o que tá por trás deles é o que evita erros. Principalmente no próximo assunto.',
        )
        self.play(FadeIn(verdade))
        self.wait(2)
        limpar(self)


class AxiomasDeOrdem(Parte):
    def construct(self):
        cab = cabecalho('Axiomas de ordem')
        legenda(
            self,
            'Os números reais não só podem ser somados e multiplicados. Eles também podem ser comparados.',
        )
        self.play(FadeIn(cab, shift=0.2 * DOWN))

        # a < b quer dizer: a está à esquerda de b na reta.
        linha = reta(conforme(-5, -3), conforme(5, 3), largura=0.88)
        linha.move_to(ponto(0, 0.1))
        significado = VGroup(
            formula('a < b', conforme(56, 44)),
            nota('a está à esquerda de b', color=TEXTO),
        ).arrange(DOWN, buff=0.2)
        significado.next_to(cab, DOWN, buff=0.5)
        legenda(
            self,
            'Pra isso existe a relação "menor que", e a reta ajuda a enxergar: a menor que b quer dizer que a tá à esquerda de b. Um número é positivo quando é maior que zero, e negativo quando é menor que zero.',
        )
        self.play(Create(linha), FadeIn(significado))

        # Tricotomia: b fica parado e a anda; só uma das três relações acende por vez.
        # O ValueTracker guarda a posição de a; os updaters movem o ponto e acendem
        # a relação verdadeira.
        pos_a = ValueTracker(-2)
        b_val = 1
        ponto_b = Dot(linha.n2p(b_val), color=SECUNDARIA, radius=0.1)
        rot_b = formula('b', conforme(40, 32), SECUNDARIA).next_to(
            ponto_b, UP, buff=0.2
        )
        ponto_a = Dot(color=PRIMARIA, radius=0.1)
        rot_a = formula('a', conforme(40, 32), PRIMARIA)
        ponto_a.add_updater(lambda d: d.move_to(linha.n2p(pos_a.get_value())))
        rot_a.add_updater(lambda r: r.next_to(ponto_a, DOWN, buff=0.35))
        casos = VGroup(
            formula('a < b', conforme(48, 38)),
            formula('a = b', conforme(48, 38)),
            formula('a > b', conforme(48, 38)),
        ).arrange(RIGHT, buff=conforme(1.2, 0.5))
        tricotomia = VGroup(
            linhas('Tricotomia: vale exatamente uma', conforme(32, 26), PRIMARIA), casos
        ).arrange(DOWN, buff=0.3)
        tricotomia.next_to(linha, DOWN, buff=1.0)

        def acender(grupo):
            v = pos_a.get_value()
            verdade = 0 if v < b_val - 0.05 else (1 if abs(v - b_val) <= 0.05 else 2)
            for i, c in enumerate(grupo):
                c.set_color(DESTAQUE if i == verdade else GRADE)

        casos.add_updater(acender)
        legenda(self, 'Os axiomas de ordem são quatro.')
        self.play(
            FadeOut(significado),
            FadeIn(ponto_b),
            FadeIn(rot_b),
            FadeIn(ponto_a),
            FadeIn(rot_a),
        )
        legenda(
            self,
            'Primeiro, a tricotomia: vale exatamente uma das três. a menor que b, a igual a b, ou a maior que b.',
        )
        self.play(FadeIn(tricotomia))
        legenda(
            self,
            'Ou seja, dois números sempre podem ser comparados, e só existe uma resposta.',
        )
        self.play(pos_a.animate.set_value(b_val), run_time=1.5)
        self.wait(0.6)
        self.play(pos_a.animate.set_value(conforme(3.5, 2.5)), run_time=1.5)
        self.wait(0.6)
        casos.clear_updaters()
        ponto_a.clear_updaters()
        rot_a.clear_updaters()
        self.play(FadeOut(VGroup(tricotomia, ponto_a, rot_a, ponto_b, rot_b, linha)))

        # Transitividade, compatibilidade com a soma e com a multiplicação,
        # sempre com 2 < 5 numa reta de 0 a 16.
        linha = NumberLine(
            x_range=[0, 16, 1],
            length=0.9 * formato.largura(),
            include_numbers=True,
            numbers_to_include=[0, 5, 10, 15],
            font_size=conforme(30, 22),
            color=TEXTO_SUAVE,
        )
        linha.move_to(ponto(0, 0.05))
        tam = conforme(44, 34)
        # No 9:16 cada regra quebra em duas linhas (\\ dentro do align* do MathTex).
        quebra = conforme(' ', ' \\\\ ')

        def marcar(valor, cor, rotulo=None):
            d = Dot(linha.n2p(valor), color=cor, radius=0.09)
            r = formula(rotulo or str(valor), conforme(34, 26), cor).next_to(
                d, UP, buff=0.2
            )
            return VGroup(d, r)

        titulo = linhas('Transitividade', conforme(36, 30), PRIMARIA)
        regra = formula(
            '\\text{se } a < b \\text{ e } b < c,' + quebra + '\\text{então } a < c',
            tam,
        )
        bloco = (
            VGroup(titulo, regra).arrange(DOWN, buff=0.25).next_to(cab, DOWN, buff=0.4)
        )
        caber(bloco, largura_max=0.9)
        ilustracao = formula(
            '2 < 5 \\text{ e } 5 < 9 \\;\\Rightarrow\\; 2 < 9', tam, SECUNDARIA
        )
        ilustracao.next_to(linha, DOWN, buff=1.0)
        caber(ilustracao, largura_max=0.9)
        dois, cinco, nove = (
            marcar(2, PRIMARIA),
            marcar(5, SECUNDARIA),
            marcar(9, TERCIARIA),
        )
        legenda(
            self,
            'Transitividade: se a é menor que b e b é menor que c, então a é menor que c.',
        )
        self.play(FadeIn(bloco), Create(linha))
        legenda(self, 'Por exemplo, 2 é menor que 5, e 5 é menor que 9...')
        self.play(FadeIn(dois), FadeIn(cinco), FadeIn(nove))
        legenda(self, '...então 2 é menor que 9.')
        self.play(Write(ilustracao))
        self.wait(1.5)
        self.play(FadeOut(nove), FadeOut(ilustracao))

        # Compatibilidade com a soma: somar 10 desloca os dois pontos igualmente.
        titulo2 = linhas('Compatibilidade com a soma', conforme(36, 30), PRIMARIA)
        regra2 = formula(
            '\\text{se } a < b,' + quebra + '\\text{então } a + c < b + c', tam
        )
        bloco2 = VGroup(titulo2, regra2).arrange(DOWN, buff=0.25).move_to(bloco)
        caber(bloco2, largura_max=0.9)
        legenda(
            self,
            'Compatibilidade com a soma: se a é menor que b, então a mais c é menor que b mais c.',
        )
        self.play(FadeTransform(bloco, bloco2))
        doze, quinze = marcar(12, PRIMARIA), marcar(15, SECUNDARIA)
        legenda(
            self,
            'Somar o mesmo número aos dois lados preserva a desigualdade. 2 é menor que 5, então 2 mais 10 é menor que 5 mais 10: 12 menor que 15.',
        )
        self.play(
            Transform(dois, doze, path_arc=-PI / 4),
            Transform(cinco, quinze, path_arc=-PI / 4),
            run_time=1.5,
        )
        ex2 = formula('2 + 10 < 5 + 10 \\;\\Rightarrow\\; 12 < 15', tam, SECUNDARIA)
        caber(ex2, largura_max=0.9)
        ex2.next_to(linha, DOWN, buff=1.0)
        esquerda = nota('quem estava à esquerda continua à esquerda').next_to(
            ex2, DOWN, buff=0.3
        )
        legenda(
            self,
            'Na reta, somar c desloca os dois pontos pela mesma distância, e quem tava à esquerda continua à esquerda.',
        )
        self.play(Write(ex2), FadeIn(esquerda))
        self.wait(1.5)
        self.play(FadeOut(dois), FadeOut(cinco), FadeOut(ex2), FadeOut(esquerda))

        # Compatibilidade com a multiplicação (c positivo): 2 < 5 vira 6 < 15.
        titulo3 = linhas(
            'Compatibilidade com a multiplicação', conforme(36, 30), PRIMARIA
        )
        regra3 = formula(
            '\\text{se } a < b \\text{ e } c > 0,'
            + quebra
            + '\\text{então } a \\cdot c < b \\cdot c',
            tam,
        )
        bloco3 = VGroup(titulo3, regra3).arrange(DOWN, buff=0.25).move_to(bloco2)
        caber(bloco3, largura_max=0.9)
        legenda(
            self,
            'E compatibilidade com a multiplicação: se a é menor que b e c é positivo, então a vezes c é menor que b vezes c.',
        )
        self.play(FadeTransform(bloco2, bloco3))
        dois, cinco = marcar(2, PRIMARIA), marcar(5, SECUNDARIA)
        self.play(FadeIn(dois), FadeIn(cinco))
        seis, quinze = marcar(6, PRIMARIA), marcar(15, SECUNDARIA)
        legenda(
            self,
            'Multiplicar os dois lados por um número positivo preserva a desigualdade. 2 menor que 5, então 2 vezes 3 é menor que 5 vezes 3: 6 menor que 15.',
        )
        self.play(Transform(dois, seis), Transform(cinco, quinze), run_time=1.5)
        ex3 = formula(
            '2 \\cdot 3 < 5 \\cdot 3 \\;\\Rightarrow\\; 6 < 15', tam, SECUNDARIA
        )
        caber(ex3, largura_max=0.9)
        ex3.next_to(linha, DOWN, buff=1.0)
        self.play(Write(ex3))
        self.wait(1)
        pergunta = linhas('E se c for negativo?', conforme(48, 38), DESTAQUE)
        pergunta.next_to(ex3, DOWN, buff=0.6)
        legenda(self, 'E se c for negativo?')
        self.play(Write(pergunta))
        self.wait(2)
        limpar(self)


class DesigualdadeInverte(Parte):
    def construct(self):
        cab = cabecalho('Por que a desigualdade inverte?')
        legenda(self, 'Por que a desigualdade inverte?')
        self.play(FadeIn(cab, shift=0.2 * DOWN))

        # Multiplicar por -1 espelha a reta em torno do zero: 2 < 5 vira -2 > -5.
        linha = reta(-6, 6, largura=0.9, font_size=conforme(30, 20))
        linha.move_to(ponto(0, 0.15))
        t = conforme(40, 30)
        dois = VGroup(Dot(linha.n2p(2), color=PRIMARIA, radius=0.1))
        cinco = VGroup(Dot(linha.n2p(5), color=SECUNDARIA, radius=0.1))
        antes = formula('2 < 5', conforme(56, 44)).next_to(cab, DOWN, buff=0.6)
        legenda(self, 'Pega 2 menor que 5...')
        self.play(Create(linha), FadeIn(dois), FadeIn(cinco), Write(antes))
        espelho = DashedLine(
            linha.n2p(0) + 0.8 * UP, linha.n2p(0) + 0.8 * DOWN, color=DESTAQUE
        )
        vezes = formula('\\times (-1)', t, DESTAQUE).next_to(espelho, DOWN, buff=0.1)
        legenda(self, '...e multiplica os dois lados por menos 1.')
        self.play(Create(espelho), FadeIn(vezes))
        # path_arc=-PI faz cada ponto girar meia volta em torno do zero até o lado
        # oposto, passando por baixo da reta (longe da fórmula em cima).
        legenda(self, 'Do lado esquerdo fica menos 2, do direito, menos 5.')
        self.play(
            dois.animate.move_to(linha.n2p(-2)),
            cinco.animate.move_to(linha.n2p(-5)),
            path_arc=-PI,
            run_time=2,
        )
        depois = formula('-2 > -5', conforme(56, 44), DESTAQUE).move_to(antes)
        explica = nota('-5 está à esquerda de -2: a desigualdade virou').next_to(
            vezes, DOWN, buff=0.5
        )
        legenda(
            self,
            'E na reta, menos 5 tá à esquerda de menos 2. Ou seja, menos 2 é maior que menos 5: a desigualdade virou. Faz sentido: multiplicar por menos 1 é como espelhar a reta em torno do zero.',
        )
        self.play(TransformMatchingShapes(antes, depois), FadeIn(explica))
        self.wait(2)
        self.play(FadeOut(VGroup(linha, dois, cinco, espelho, vezes, depois, explica)))

        # O teorema e a prova em passos curtos.
        teorema = enunciado(
            '',
            '',
            '\\text{se } a < b \\text{ e } c < 0,'
            + conforme(' ', ' \\\\ ')
            + '\\text{então } a \\cdot c > b \\cdot c',
            tipo='Teorema.',
        )
        caber(teorema, largura_max=0.92)
        teorema.next_to(cab, DOWN, buff=0.3)
        prova = passos_com_razao(
            [
                ('0 < b - a', 'somando -a aos dois lados de a < b'),
                ('0 < -c', 'somando -c aos dois lados de c < 0'),
                (
                    '0 \\cdot (-c) < (b - a) \\cdot (-c)',
                    'compatibilidade com a multiplicação',
                ),
                ('0 < a \\cdot c - b \\cdot c', 'distributividade e (-1)·(-1) = 1'),
                ('b \\cdot c < a \\cdot c', 'somando b·c aos dois lados'),
            ],
            tamanho=conforme(40, 30),
        )
        no_espaco(prova, teorema, buff=0.35)
        legenda(
            self,
            'Mas isso foi um exemplo. Vamos ao teorema: se a é menor que b e c é negativo, então a vezes c é maior que b vezes c.',
        )
        self.play(FadeIn(teorema[0]), Write(teorema[-1]))
        falas = [
            'Somando menos a aos dois lados de a menor que b, fica zero menor que b menos a. Ou seja, b menos a é positivo.',
            'Somando menos c aos dois lados de c menor que zero, fica zero menor que menos c. Menos c também é positivo.',
            'Agora multiplica os dois lados de zero menor que b menos a pelo positivo menos c, pela compatibilidade com a multiplicação.',
            'O lado esquerdo vira zero. No direito, usando a distributividade e que menos 1 vezes menos 1 dá 1, sobra a vezes c menos b vezes c.',
            'Somando b vezes c aos dois lados, fica b vezes c menor que a vezes c. A desigualdade inverteu.',
        ]
        for linha_, fala in zip(prova, falas, strict=True):
            legenda(self, fala)
            self.play(FadeIn(linha_, shift=0.2 * UP), run_time=0.8)
            self.wait(0.6)
        self.play(Circumscribe(prova[-1][0], color=CORRETO))
        self.wait(1.5)
        self.play(FadeOut(prova), FadeOut(teorema))

        # O erro mais comum nas inequações: esquecer de virar.
        t = conforme(60, 46)
        inicio = formula('-2x < 6', t)
        acao = nota(
            'multiplicar os dois lados por -1/2 (negativo): a desigualdade vira',
            color=DESTAQUE,
        )
        certo = formula('x > -3', t, CORRETO)
        errado = formula('x < -3', t, ERRO)
        respostas = VGroup(certo, errado).arrange(RIGHT, buff=conforme(2.0, 1.0))
        teste = VGroup(
            nota('teste com x = 0:'),
            formula(
                '-2 \\cdot 0 < 6 \\quad \\text{e} \\quad 0 > -3',
                conforme(40, 30),
                CORRETO,
            ),
        ).arrange(DOWN, buff=0.2)
        regra_final = nota(
            'com ≤ e ≥ é igual: somar preserva, multiplicar por positivo\npreserva, multiplicar por negativo inverte'
        )
        tudo = VGroup(inicio, acao, respostas, teste, regra_final).arrange(
            DOWN, buff=0.45
        )
        no_espaco(tudo, cab)
        legenda(
            self,
            'Esquecer de inverter a desigualdade é o erro mais comum nas inequações. Olha: menos 2x menor que 6.',
        )
        self.play(Write(inicio))
        legenda(
            self,
            'Pra isolar o x, a gente multiplica os dois lados por menos um meio, que é negativo. Então a desigualdade vira...',
        )
        self.play(FadeIn(acao))
        legenda(self, '...e fica x maior que menos 3.')
        self.play(Write(certo))
        legenda(
            self,
            'Se você esquecer de virar, chega em x menor que menos 3, que é exatamente o contrário da resposta.',
        )
        self.play(FadeIn(errado))
        cruz = Cross(errado, stroke_color=ERRO, stroke_width=8)
        self.play(Create(cruz))
        legenda(
            self,
            'Testa: x igual a zero satisfaz menos 2 vezes zero menor que 6, e de fato zero é maior que menos 3.',
        )
        self.play(FadeIn(teste))
        self.wait(1)
        legenda(
            self,
            'E com menor ou igual e maior ou igual vale o mesmo: somar preserva, multiplicar por positivo preserva, multiplicar por negativo inverte.',
        )
        self.play(FadeIn(regra_final))
        self.wait(2.5)
        limpar(self)


# ---------------------------------------------------------------------------
# Resumo e encerramento
# ---------------------------------------------------------------------------


class Resumo(Parte):
    def construct(self):
        cab = cabecalho('Resumo')
        legenda(
            self,
            'Resumindo. Todos esses axiomas valem pra quaisquer números reais a, b e c.',
        )
        self.play(FadeIn(cab, shift=0.2 * DOWN))

        linhas_tab = [
            (
                'Existência e unicidade',
                'a + b \\in \\mathbb{R}',
                'a \\cdot b \\in \\mathbb{R}',
            ),
            ('Comutatividade', 'a + b = b + a', 'a \\cdot b = b \\cdot a'),
            (
                'Associatividade',
                '(a + b) + c = a + (b + c)',
                '(a \\cdot b) \\cdot c = a \\cdot (b \\cdot c)',
            ),
            ('Elemento neutro', 'a + 0 = a', 'a \\cdot 1 = a,\\ 1 \\neq 0'),
            (
                'Oposto e inverso',
                'a + (-a) = 0',
                'a \\cdot \\tfrac{1}{a} = 1,\\ a \\neq 0',
            ),
        ]
        t = conforme(36, 30)
        tn = conforme(28, 24)
        cabeca = VGroup(
            linhas('Axioma', tn, TEXTO_SUAVE),
            linhas('Soma', tn, PRIMARIA),
            linhas('Multiplicação', tn, SECUNDARIA),
        )
        filas = VGroup()
        for nome, s, m in linhas_tab:
            filas.add(VGroup(linhas(nome, tn, TEXTO), formula(s, t), formula(m, t)))

        if vertical():
            # 9:16: cada axioma vira um bloco: nome em cima, soma e multiplicação embaixo.
            blocos = VGroup(
                *(
                    VGroup(f[0], VGroup(f[1], f[2]).arrange(DOWN, buff=0.12)).arrange(
                        DOWN, buff=0.12
                    )
                    for f in filas
                )
            )
            for b in blocos:
                b[1][0].set_color(PRIMARIA)
                b[1][1].set_color(SECUNDARIA)
            tabela = blocos.arrange(DOWN, buff=0.35)
        else:
            # 16:9: três colunas; cada coluna centralizada na sua largura.
            larguras = [max(f[i].width for f in [*filas, cabeca]) for i in range(3)]
            xs = [0, larguras[0] / 2 + 0.6 + larguras[1] / 2]
            xs.append(xs[1] + larguras[1] / 2 + 0.6 + larguras[2] / 2)
            todas = [cabeca, *filas]
            y = 0
            for f in todas:
                for i in range(3):
                    f[i].move_to([xs[i], y, 0])
                y -= max(p.height for p in f) + 0.35
            tabela = VGroup(*todas)
        distrib = VGroup(
            nota('distributividade (liga as duas):', color=DESTAQUE),
            formula('a \\cdot (b + c) = a \\cdot b + a \\cdot c', t),
        ).arrange(DOWN, buff=0.15)
        defs = VGroup(
            formula('a - b = a + (-b)', t),
            formula('\\frac{a}{b} = a \\cdot \\frac{1}{b},\\ b \\neq 0', t),
        ).arrange(RIGHT, buff=0.8)
        defs = VGroup(nota('definições:'), defs).arrange(DOWN, buff=0.15)
        tudo = VGroup(tabela, distrib, defs).arrange(DOWN, buff=0.5)
        no_espaco(tudo, cab)

        legenda(
            self,
            'Na soma e na multiplicação: existência e unicidade, comutatividade, associatividade, elemento neutro, e o oposto e o inverso.',
        )
        if not vertical():
            self.play(FadeIn(tabela[0]))
            for f in tabela[1:]:
                self.play(FadeIn(f, shift=0.1 * UP), run_time=0.7)
        else:
            for b in tabela:
                self.play(FadeIn(b, shift=0.1 * UP), run_time=0.7)
        self.wait(1)
        legenda(
            self,
            'A distributividade não cabe em nenhuma das colunas, porque liga as duas.',
        )
        self.play(FadeIn(distrib))
        self.wait(1)
        legenda(
            self,
            'E as definições: subtrair é somar o oposto, e dividir é multiplicar pelo inverso.',
        )
        self.play(FadeIn(defs))
        self.wait(3)
        limpar(self)


class Encerramento(Parte):
    def construct(self):
        # A pergunta do começo e a resposta honesta.
        pergunta = formula('\\text{Por que } 2 + 3 = 3 + 2\\text{?}', conforme(64, 48))
        resposta = linhas(
            'porque essa é uma das regras do jogo', conforme(40, 32), DESTAQUE
        )
        topo = VGroup(pergunta, resposta).arrange(DOWN, buff=0.5)
        caber(topo, largura_max=0.9)
        topo.move_to(ponto(0, 0.1))
        legenda(
            self,
            'A gente começou com uma pergunta que parecia boba: por que 2 mais 3 é igual a 3 mais 2?',
        )
        self.play(Write(pergunta))
        legenda(
            self,
            'E a resposta mais honesta é: porque essa é uma das regras do jogo. Um punhado de axiomas, que cabem numa tabela, sustenta toda a aritmética que você já fez na vida.',
        )
        self.play(FadeIn(resposta, shift=0.2 * UP))
        self.wait(1.5)
        self.play(FadeOut(topo))

        # As três respostas do vídeo.
        t = conforme(32, 28)
        respostas = VGroup(
            VGroup(
                linhas('não se divide por zero', t, TEXTO),
                linhas('porque isso faria 1 = 0', t, ERRO),
            ),
            VGroup(
                linhas('menos com menos dá mais', t, TEXTO),
                linhas('porque os axiomas obrigam', t, CORRETO),
            ),
            VGroup(
                linhas('a desigualdade vira', t, TEXTO),
                linhas(
                    'porque multiplicar por um negativo espelha a reta', t, PRIMARIA
                ),
            ),
        )
        for r in respostas:
            r.arrange(DOWN, buff=0.12)
        respostas.arrange(DOWN, buff=0.6)
        caber(respostas, largura_max=0.9, altura_max=0.8)
        respostas.move_to(ponto(0, 0))
        falas = [
            'Não se divide por zero porque isso faria 1 igual a 0.',
            'Menos com menos dá mais porque os axiomas obrigam.',
            'E a desigualdade vira porque multiplicar por um negativo espelha a reta.',
        ]
        for r, fala in zip(respostas, falas, strict=True):
            legenda(self, fala)
            self.play(FadeIn(r[0]))
            self.play(FadeIn(r[1], shift=0.2 * UP))
            self.wait(0.8)
        self.wait(1)
        self.play(FadeOut(respostas))

        # Kronecker de novo, e quem escreveu as regras.
        citacao = Citacao(
            'Deus criou os números inteiros;\ntodo o resto é obra do homem.',
            'Leopold Kronecker',
        )
        legenda(self, 'Kronecker dizia que Deus criou os inteiros. Talvez.')
        citacao.animar(self, tempo_texto=2, pausa=1)
        self.wait(1)
        self.play(citacao.animate.scale(0.7).to_edge(UP, buff=conforme(1.0, 1.5)))
        nomes = VGroup(
            *(
                linhas(n, conforme(36, 30), c)
                for n, c in (
                    ('sumérios contando em grupos de 60', PRIMARIA),
                    ('escribas egípcios repartindo pães', ALERTA),
                    ('Brahmagupta somando dívidas', SECUNDARIA),
                    ('Peano organizando tudo em uma lista', TERCIARIA),
                )
            )
        ).arrange(DOWN, buff=0.3)
        herdamos = linhas('Nós só herdamos o resultado.', conforme(36, 30), TEXTO)
        bloco = VGroup(nomes, herdamos).arrange(DOWN, buff=0.6)
        no_espaco(bloco, citacao)
        legenda(
            self,
            'Mas as regras que deixam a gente fazer conta com eles foram escritas por gente: sumérios contando em grupos de 60, escribas egípcios repartindo pães, Brahmagupta somando dívidas, Peano organizando tudo numa lista.',
        )
        for n in nomes:
            self.play(FadeIn(n, shift=0.2 * RIGHT), run_time=0.7)
        legenda(self, 'A gente só herdou o resultado.')
        self.play(FadeIn(herdamos))
        self.wait(2)
        legenda(
            self,
            'Nos próximos vídeos da série, essas regras vão estar por trás de cada conta. E agora que você sabe de onde elas vêm, nenhum sinal vai te pegar desprevenido. Até a próxima!',
        )
        encerramento(self, 'Até a próxima!')


# O vídeo inteiro: todas as partes acima, na ordem do arquivo (ver estilo/partes.py).
class Video(VideoCompleto):
    pass

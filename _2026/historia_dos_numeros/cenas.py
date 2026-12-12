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

        # Título do vídeo.
        legenda(
            self,
            'Os números estão tão presentes no dia a dia que parece que sempre existiram, prontos. Hoje a gente vai ver de onde eles vieram e como eles se organizam em conjuntos.',
        )
        abertura(
            self,
            conforme(
                'Uma breve história dos números', 'Uma breve história\ndos números'
            ),
            conforme('e os conjuntos numéricos', 'e os conjuntos\nnuméricos'),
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
            'E uma das regras dele dizia que dívida vezes dívida dá fortuna. Guarda isso: no vídeo sobre os axiomas, a gente prova essa regra.',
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


class Encerramento(Parte):
    def construct(self):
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

from manim import *

from estilo import *


class Abertura(Parte):
    def construct(self):
        # O erro do começo do artigo: a desigualdade que deveria ter virado.
        erro = linhas(
            conforme(
                'uma desigualdade que deveria ter virado e não virou',
                'uma desigualdade que deveria\nter virado e não virou',
            ),
            conforme(44, 34),
            ERRO,
        )
        erro.move_to(ponto(0, 0.05))
        legenda(
            self,
            'Muito erro em física, em cálculo ou no ENEM não tá no assunto difícil. Depois de montar o raciocínio e escrever as fórmulas, o que derruba é a matemática básica. E um clássico é a desigualdade que devia ter virado e não virou.',
        )
        self.play(FadeIn(erro, shift=0.2 * UP))
        self.wait(1.5)
        self.play(FadeOut(erro))

        # Título do vídeo.
        legenda(
            self,
            'Hoje a gente vai ver o que o sinal de igual e o de menor que obedecem, e provar por que a desigualdade inverte quando a gente multiplica por um número negativo.',
        )
        abertura(
            self,
            conforme(
                'Por que a desigualdade inverte?', 'Por que a\ndesigualdade inverte?'
            ),
            conforme('Igualdades e desigualdades', 'Igualdades e\ndesigualdades'),
            pausa=2,
        )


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


class Encerramento(Parte):
    def construct(self):
        # A resposta do vídeo.
        t = conforme(32, 28)
        respostas = VGroup(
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
            'A desigualdade vira porque multiplicar por um negativo espelha a reta.',
        ]
        for r, fala in zip(respostas, falas, strict=True):
            legenda(self, fala)
            self.play(FadeIn(r[0]))
            self.play(FadeIn(r[1], shift=0.2 * UP))
            self.wait(0.8)
        self.wait(1)
        self.play(FadeOut(respostas))

        legenda(
            self,
            'Nos próximos vídeos da série, essas regras vão estar por trás de cada conta. E agora que você sabe de onde elas vêm, nenhum sinal vai te pegar desprevenido. Até a próxima!',
        )
        encerramento(self, 'Até a próxima!')


# O vídeo inteiro: todas as partes acima, na ordem do arquivo (ver estilo/partes.py).
class Video(VideoCompleto):
    pass

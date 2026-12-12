from manim import *

from estilo import *


class Abertura(Parte):
    def construct(self):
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

        # Título do vídeo.
        legenda(
            self,
            'Então hoje a gente vai atrás das poucas regras, os axiomas, de onde sai toda a aritmética. E no fim você vai conseguir provar que menos com menos dá mais.',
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

        # As duas respostas do vídeo.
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
        )
        for r in respostas:
            r.arrange(DOWN, buff=0.12)
        respostas.arrange(DOWN, buff=0.6)
        caber(respostas, largura_max=0.9, altura_max=0.8)
        respostas.move_to(ponto(0, 0))
        falas = [
            'Não se divide por zero porque isso faria 1 igual a 0.',
            'Menos com menos dá mais porque os axiomas obrigam.',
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

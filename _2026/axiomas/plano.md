# Plano de cenas

<!--
Usado quando o vídeo segue o artigo (campo "artigo" do video.md) em vez de um roteiro
escrito no video.md. O Claude propõe este plano a partir do artigo e o autor aprova
antes de qualquer animação. Se o video.md tiver blocos "## Cena:", ele é a fonte e
este arquivo fica vazio.

Um bloco por cena, na ordem do vídeo. O nome depois de "Cena:" é o nome da classe em
cenas.py e o nome usado em cortes.md.

## Cena: NomeDaClasse

**Artigo:**
seção ou trecho do artigo que esta cena cobre.

**Visual:**
o que aparece na tela (textos e fórmulas tirados do artigo).
-->

## Cena: Abertura

**Artigo:**
Epígrafe (Kronecker) e introdução, até "Então pegue papel e caneta".

**Visual:**
A citação de Kronecker com o componente `Citacao`. Um mostrador de relógio cujos 60 minutos se acendem um a um, com "uns 5 mil anos" e uma linha do tempo curta: sumérios → babilônios → astrônomos gregos → horas. Depois, três frases empilhadas: $2 + 3 = 3 + 2$, "não se divide por zero", "menos com menos dá mais", e um grande "por quê?" em `DESTAQUE`. Fecha com o `CartaoTitulo` do vídeo.

## Cena: Contar

**Artigo:**
"Uma breve história dos números" → "Contar".

**Visual:**
Ovelhas estilizadas (formas simples) aparecendo uma a uma, cada uma com um número embaixo: $1, 2, 3, \dots$. "$-7$ ovelhas" e "meia ovelha" aparecem e são riscados em `ERRO`.

## Cena: SistemaPosicional

**Artigo:**
"Os babilônios e o valor da posição".

**Visual:**
O número $222$, com cada $2$ ligado por uma seta ao seu valor: duzentos, vinte, dois ("mesmo símbolo, três valores diferentes"). Em seguida, as casas rotuladas em base 60, com uma casa vazia piscando como "espaço" e, depois, ganhando um sinal de posição vazia.

## Cena: EgipciosEPiramides

**Artigo:**
"Os egípcios e as pirâmides".

**Visual:**
Três hieróglifos desenhados com formas simples (traço = 1, arco = 10, corda enrolada = 100). O 23 montado com dois arcos e três traços, que se embaralham para mostrar que a ordem não importa; "999 exigia 27 símbolos". Depois, a face de uma pirâmide como triângulo: 1 côvado de altura, 5 palmos e 2 dedos na horizontal, e o ângulo $51{,}8°$. Termina com pães repartidos entre dez homens e uma fração surgindo.

## Cena: NegativosEZero

**Artigo:**
"Zero, dívidas e números negativos".

**Visual:**
Varetas vermelhas (positivas) e pretas (negativas) da China, "há uns 2 mil anos". Depois "Índia, 628, Brahmagupta": duas colunas, **fortunas** e **dívidas**, e a regra "dívida vezes dívida dá fortuna" marcada em `DESTAQUE`. Por fim "1544, Michael Stifel: *numeri absurdi*", riscado.

## Cena: DiagonalDoQuadrado

**Artigo:**
"A diagonal do quadrado" e o parágrafo "Repare no padrão".

**Visual:**
Quadrado de lado $1$ com a diagonal traçada e rotulada $\sqrt{2}$: não pode ser escrita como fração. Em seguida, o padrão em quatro linhas: contar → naturais; dívidas → negativos; repartir → frações; diagonal do quadrado → números que não são frações.

## Cena: PertenceEContido

**Artigo:**
Abertura de "Conjuntos numéricos" (conjunto, elemento, $\in$ e $\subset$).

**Visual:**
Um conjunto como região com pontos dentro. $a \in A$ com um ponto entrando na região ("pertence"), exemplo $3 \in \mathbb{N}$. $A \subset B$ com uma região inteira cabendo dentro de outra ("está contido").

## Cena: NaturaisEInteiros

**Artigo:**
"Os números naturais" e "Os números inteiros".

**Visual:**
$\mathbb{N} = \{0, 1, 2, 3, 4, \dots\}$; os três pontinhos se estendem com "+1" repetido. "Nesta série, o zero é natural" e $\mathbb{N}^* = \{1, 2, 3, 4, \dots\}$ com o zero saindo. Depois $\mathbb{Z} = \{\dots, -3, -2, -1, 0, 1, 2, 3, \dots\}$, com os negativos surgindo espelhados à esquerda do zero numa reta, a nota *Zahlen* e $\mathbb{N} \subset \mathbb{Z}$.

## Cena: Racionais

**Artigo:**
"Os números racionais".

**Visual:**
$\mathbb{Q} = \left\{ \frac{a}{b} \;\middle|\; a \in \mathbb{Z},\ b \in \mathbb{Z},\ b \neq 0 \right\}$, com a barra vertical destacada ("tal que") e "quociente". Exemplos $\frac{1}{2}$, $-\frac{3}{4}$, $\frac{7}{1}$, $0{,}25 = \frac{1}{4}$. A pegadinha: $0{,}333\dots$ com as casas rolando, que vira $\frac{1}{3}$. Por fim $n = \frac{n}{1}$ e $\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q}$.

## Cena: RetaEIrracionais

**Artigo:**
"A reta numérica e os números irracionais" (sem o quadro "Para os curiosos").

**Visual:**
Reta numérica com o zero e o $1$; frações vão sendo marcadas e, entre duas quaisquer, aparece a média. Um quadrado de lado $1$ apoiado na reta a partir do zero; a diagonal gira como um compasso até deitar na reta e marca $\sqrt{2}$, que nenhuma fração atinge. A pegadinha: $\pi = \frac{\pi}{1}$, com "de dois inteiros" em `DESTAQUE`. Fecha com $\sqrt{2} = 1{,}41421356\dots$, $\pi = 3{,}14159265\dots$, $e = 2{,}71828182\dots$ e o símbolo $\mathbb{I}$.

## Cena: RaizDeDoisIrracional

**Artigo:**
Quadro "Para os curiosos: por que $\sqrt{2}$ é irracional?".

**Visual:**
A prova por contradição em passos que se transformam um no outro: $\sqrt{2} = \frac{a}{b}$ (simplificada) → $a^2 = 2b^2$ → $a$ par → $a = 2k$ → $b^2 = 2k^2$ → $b$ par → "Contradição!" em `ERRO`.

## Cena: ConjuntosNumericos

**Artigo:**
"Os números reais" e as duas figuras do artigo.

**Visual:**
$\mathbb{R} = \mathbb{Q} \cup \mathbb{I}$, com "união". A reta da figura do artigo, com $-2, -1, 0, \frac{1}{2}, 1, 2$ em `PRIMARIA` e $\sqrt{2}, \pi$ em `ALERTA` (laranja, como no artigo). Depois o diagrama montado camada por camada: $\mathbb{N}$ dentro de $\mathbb{Z}$, dentro de $\mathbb{Q}$, e $\mathbb{I}$ ao lado de $\mathbb{Q}$, ambos dentro de $\mathbb{R}$. Refeito em Manim (não o SVG) para poder animar.

## Cena: OQueEAxioma

**Artigo:**
"O que é um axioma, afinal?", até Peano.

**Visual:**
Uma cadeia de "por quê?" descendo a partir de $2 + 3 = 5$ até parar num bloco "axiomas: aceitos sem prova". Um tabuleiro com um bispo andando na diagonal. Linha do tempo: 300 a.C., Euclides, *Os Elementos* (5 postulados, 5 noções comuns); século XIX, Lobachevsky, Bolyai e Riemann (o quinto postulado trocado); 1889, Peano (todo número tem um sucessor).

## Cena: AxiomaDefinicaoTeorema

**Artigo:**
"O que é um axioma, afinal?", dos três termos até o fim da seção.

**Visual:**
Três cartões: **Axioma**, **Definição**, **Teorema**, cada um com o exemplo do artigo. Depois "um exemplo não prova nada": $2 + 9 = 9 + 2$ ao lado de três cisnes brancos. Fecha com "axiomas de corpo" valendo em $\mathbb{R}$ e a ordem de cada axioma: enunciado, em palavras, exemplo, contraexemplo.

## Cena: ExistenciaDaSoma

**Artigo:**
"Existência e unicidade da soma".

**Visual:**
Enunciado com $a + b = c$ e "único" destacado. $4 + 3 = 7$; um "$8$ numa terça" aparece e é riscado. Contraexemplo: os ímpares como região, e $3 + 5 = 8$ saindo dela.

## Cena: ComutatividadeDaSoma

**Artigo:**
"Comutatividade da soma".

**Visual:**
$a + b = b + a$ com as parcelas trocando de lugar. Exemplo $2 + 9 = 11$ e $9 + 2 = 11$ como duas barras na mesma escala, com as partes trocadas e o mesmo comprimento total. Contraexemplo: meia e sapato; $5 - 3 = 2$ e $3 - 5 = -2$ em `ERRO`.

## Cena: AssociatividadeDaSoma

**Artigo:**
"Associatividade da soma".

**Visual:**
$(a + b) + c = a + (b + c)$ com só os parênteses se movendo. Exemplo $(1 + 7) + 3$ e $1 + (7 + 3)$ calculados lado a lado. Contraexemplo com a subtração: $3$ contra $7$. Fecha com o par "comutatividade: ordem" / "associatividade: agrupamento".

## Cena: NeutroEOposto

**Artigo:**
"Existência do elemento neutro da soma" e "Existência do oposto".

**Visual:**
$a + 0 = a$ com $9 + 0 = 9$. Depois $a + (-a) = 0$ na reta: $5$ e $-5$ simétricos, um deslocamento de $+5$ seguido de $-5$ voltando ao zero. Contraexemplo: só os naturais na reta, o $5$ sem parceiro; entram os inteiros e ele acha. Aviso: **oposto** (soma) e **inverso** (multiplicação) são coisas diferentes.

## Cena: Subtracao

**Artigo:**
"Subtração".

**Visual:**
Definição $a - b = a + (-b)$ e $3 - 5 = 3 + (-5) = -2$. Lembrete dos dois contraexemplos. Depois $10 - 5 - 2 = 10 + (-5) + (-2)$, com as parcelas se reagrupando em $10 + (-7) = 3$.

## Cena: AxiomasDaMultiplicacao

**Artigo:**
Abertura de "Axiomas da multiplicação" até "Existência do inverso".

**Visual:**
Os axiomas da soma numa coluna e os da multiplicação aparecendo ao lado, um por um, como "parentes": existência ($4 \cdot 3 = 12$), comutatividade ($2 \cdot 3 = 3 \cdot 2$; contraexemplo $6 \div 3$ e $3 \div 6$), associatividade ($60$ e $60$; contraexemplo $2$ e $8$), neutro $a \cdot 1 = a$ com "$1 \neq 0$" em `DESTAQUE`, inverso $a \cdot \frac{1}{a} = 1$ com "$a \neq 0$" em `DESTAQUE` (contraexemplo: $2$ sem inverso em $\mathbb{Z}$). Nota de notação: $a \cdot b$, $3x$, mas $32$ não é $3 \cdot 2$.

## Cena: Distributividade

**Artigo:**
"Distributividade".

**Visual:**
$a \cdot (b + c) = a \cdot b + a \cdot c$ com o "chuveirinho" (setas do $a$ para cada parcela). Exemplo como área: um retângulo $3 \times 7$ que se divide em $3 \times 2$ e $3 \times 5$, $21 = 6 + 15$. Contraexemplo: $2 + (3 \cdot 4) = 14$ contra $(2 + 3) \cdot (2 + 4) = 30$.

## Cena: Divisao

**Artigo:**
"Divisão".

**Visual:**
Definição $\frac{a}{b} = a \cdot \frac{1}{b}$, com $b \neq 0$, e $\frac{12}{4} = 12 \cdot \frac{1}{4} = 3$, no mesmo layout da cena Subtracao.

## Cena: DivisaoPorZero

**Artigo:**
"Por que não se divide por zero?".

**Visual:**
"Brahmagupta: $0 \div 0 = 0$" riscado. A prova de $a \cdot 0 = 0$ como cadeia de igualdades que se transformam, com o nome do axioma de cada passo ao lado (neutro, distributividade, oposto, associatividade). Depois $0 \cdot z = 1$ e $0 \cdot z = 0$ se juntam em $1 = 0$, que colide com "$1 \neq 0$" em `ERRO`.

## Cena: MenosComMenos

**Artigo:**
Quadro "Por que menos com menos dá mais?".

**Visual:**
A cadeia $a + (-1) \cdot a = 1 \cdot a + (-1) \cdot a = (1 + (-1)) \cdot a = 0 \cdot a = 0$, com o axioma de cada passo. Conclusão $(-1) \cdot a = -a$. Com $a = -1$: $(-1) \cdot (-1) = -(-1) = 1$. Volta o "dívida vezes dívida dá fortuna" da cena NegativosEZero.

## Cena: PropriedadesDaIgualdade

**Artigo:**
"Propriedades da igualdade".

**Visual:**
Reflexiva, simétrica e transitiva, e as duas consequências (somar $c$, multiplicar por $c$) como uma balança que continua equilibrada. Resolução de $x + 5 = 12$: o "passa para o outro lado" mostrado como $+(-5)$ aparecendo nos dois lados, até $x = 7$. O mesmo com $3x = 12$ e $\frac{1}{3}$, até $x = 4$.

## Cena: AxiomasDeOrdem

**Artigo:**
"Axiomas de ordem".

**Visual:**
Reta numérica: $a < b$ como "$a$ à esquerda de $b$". Tricotomia (três casos, só um aceso). Transitividade com $2 < 5$ e $5 < 9$. Compatibilidade com a soma: os pontos $2$ e $5$ deslizam juntos $+10$ até $12$ e $15$. Compatibilidade com a multiplicação: $\times 3$, $6 < 15$. Termina com "E se $c$ for negativo?".

## Cena: DesigualdadeInverte

**Artigo:**
"Por que a desigualdade inverte?".

**Visual:**
$2 < 5$ na reta; multiplicar por $-1$ espelha a reta em torno do zero e os pontos trocam de lado: $-2 > -5$. O teorema e a prova em passos curtos. Depois $-2x < 6$ → multiplicar por $-\frac{1}{2}$ → $x > -3$, com o erro $x < -3$ em `ERRO` e o teste $x = 0$ em `CORRETO`.

## Cena: Resumo

**Artigo:**
"Resumo".

**Visual:**
A tabela do artigo (Soma e Multiplicação) montada linha a linha, com a distributividade embaixo ligando as duas colunas e as duas definições.

## Cena: Encerramento

**Artigo:**
"Concluindo".

**Visual:**
As três respostas em sequência: dividir por zero faria $1 = 0$; menos com menos dá mais porque os axiomas obrigam; a desigualdade vira porque multiplicar por um negativo espelha a reta. A citação de Kronecker volta, seguida dos nomes da história (sumérios, escribas egípcios, Brahmagupta, Peano). Fecha com o `encerramento`.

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
Introdução: de "Os números estão tão presentes no dia a dia" até "Então pegue papel e caneta".

**Visual:**
Três frases empilhadas: $2 + 3 = 3 + 2$, "não se divide por zero", "menos com menos dá mais", e um grande "por quê?" em `DESTAQUE`. Fecha com o `CartaoTitulo` do vídeo.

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

## Cena: Resumo

**Artigo:**
"Resumo".

**Visual:**
A tabela do artigo (Soma e Multiplicação) montada linha a linha, com a distributividade embaixo ligando as duas colunas e as duas definições.

## Cena: Encerramento

**Artigo:**
"Concluindo".

**Visual:**
A pergunta do começo e "porque essa é uma das regras do jogo". Depois, duas respostas em sequência: dividir por zero faria $1 = 0$; menos com menos dá mais porque os axiomas obrigam. Fecha com o `encerramento`.

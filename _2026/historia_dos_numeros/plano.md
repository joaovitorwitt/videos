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
Epígrafe (Kronecker) e o começo da introdução, até "o 60 dos sumérios sobreviveu até o seu celular"; "Os números estão tão presentes no dia a dia que parece que sempre existiram, prontos".

**Visual:**
A citação de Kronecker com o componente `Citacao`. Um mostrador de relógio cujos 60 minutos se acendem um a um, com "uns 5 mil anos" e uma linha do tempo curta: sumérios → babilônios → astrônomos gregos → horas. Fecha com o `CartaoTitulo` do vídeo.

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

## Cena: Encerramento

**Artigo:**
"Concluindo": o parágrafo do Kronecker e de quem escreveu as regras.

**Visual:**
A citação de Kronecker volta, seguida dos nomes da história (sumérios, escribas egípcios, Brahmagupta, Peano) e de "Nós só herdamos o resultado.". Fecha com o `encerramento`.

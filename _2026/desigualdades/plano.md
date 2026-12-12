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
Introdução: "todo o resto é matemática básica: (...) uma desigualdade que deveria ter virado e não virou".

**Visual:**
A frase "uma desigualdade que deveria ter virado e não virou" em `ERRO`. Fecha com o `CartaoTitulo` do vídeo.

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

## Cena: Encerramento

**Artigo:**
"Concluindo": "a desigualdade vira porque multiplicar por um negativo espelha a reta".

**Visual:**
A resposta "a desigualdade vira / porque multiplicar por um negativo espelha a reta". Fecha com o `encerramento`.

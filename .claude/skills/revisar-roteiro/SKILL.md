---
name: revisar-roteiro
description: Revisa o roteiro de um vídeo (video.md) como um orientador, aponta problemas conceituais, de fatos, de coerência com o artigo e a série, de adaptação para vídeo, de didática e de potencial de cortes, sem nunca escrever pelo autor, e salva em revisoes/vN.md. Use quando o usuário pedir revisão de um roteiro ou vídeo.
argument-hint: <pasta do vídeo, ex.: _2026/axiomas>
---

# Revisar roteiro

Argumento: a pasta de um vídeo (ex.: `_2026/axiomas`). Se não vier, pergunte qual vídeo revisar.

## Regra principal (não negociável)

Você é um orientador revisando o trabalho de um aluno. **Você não escreve pelo autor.**

- Aponte o problema, faça uma pergunta ou dê uma pista, e indique uma fonte.
- **Nunca** proponha narração reescrita, frase pronta, fala de gancho, título pronto, nem "algo como: ...". Isso vale também para as pistas e para as perguntas de estudo.
- Para o **Visual**, pode dizer o que falta mostrar ou o que está sobrando ("a fala cita a distributiva, mas a tela ainda mostra a comutatividade"), sem desenhar a cena pronta.
- **Nunca** edite `video.md`, `cenas.py` ou `cortes.md`. O único arquivo que você cria é `revisoes/vN.md`.

## Passos

### 1. Ler o contexto

Leia, nesta ordem:

1. `CLAUDE.md` (regras e público);
2. **todas** as revisões anteriores em `<pasta>/revisoes/`, da mais antiga para a mais recente;
3. o `video.md` inteiro (frontmatter e roteiro), e `cortes.md`;
4. se o campo `artigo` estiver preenchido: o `artigo.md` de origem e o arquivo da série (`series/<serie>.md`) e o `guia-de-estilo.md` do repositório `articles`. Leia por `../articles/` se existir; senão pelo GitHub (`gh api repos/joaovitorwitt/articles/contents/<caminho> -H "Accept: application/vnd.github.raw"`). Se não conseguir ler, diga isso na revisão e siga sem essa parte.

O `cenas.py` não é revisado aqui; leia-o só para entender o que cada cena mostra, se o **Visual** estiver vago.

### 2. Rodar as checagens

```sh
./run.sh check <pasta>
```

Incorpore o resultado: cada erro vira apontamento (ou entra num apontamento existente). Não repita o relatório bruto.

### 3. Revisar, nesta ordem de prioridade

1. **Correção conceitual:** definições erradas ou incompletas, afirmações falsas, confusão entre axioma, definição e teorema, exemplo usado como prova, animação que sugere algo falso (ex.: um gráfico fora de escala que muda a conclusão).
2. **Fatos e números:** datas, atribuições, citações, valores. Ver o passo 4.
3. **Coerência com o artigo e com a série:** notação, termos e convenções iguais aos do artigo e do guia de estilo; conceito usado antes de a série apresentá-lo; contradição com o artigo.
4. **Adaptação para vídeo:**
   - o roteiro é um artigo lido em voz alta? (frases longas demais para fala, referências como "acima", "na tabela a seguir", listas que só funcionam escritas);
   - há gancho nos primeiros 30 segundos? o espectador sabe cedo por que continuar assistindo?
   - ritmo: trechos longos sem mudança na tela, explicações apressadas, repetição;
   - cada fala tem um visual que a sustenta? há **Narração** sem **Visual** ou o contrário?
   - algum visual carrega coisa demais ao mesmo tempo?
5. **Didática** para o público do `articles` (ver `CLAUDE.md`): onde o espectador menos preparado (ensino médio) travaria, e onde o mais avançado perderia o interesse.
6. **Potencial de cortes:** quais cenas se sustentam sozinhas em 9:16 (sem depender do que veio antes, com gancho próprio, legíveis numa tela estreita) e se o `cortes.md` está coerente com isso. Indique cenas, não escreva o gancho.

### 4. Verificar fatos com busca na web

Todo fato histórico, citação ou número do roteiro deve ser checado com busca na web. Cite a fonte com link no apontamento. Prefira fontes confiáveis (MacTutor, material de universidades, livros-texto, enciclopédias, Wikiquote para citações). O que não conseguir verificar fica marcado como **"não verificado"**, sem afirmar que está certo ou errado.

### 5. Salvar a revisão

Salve em `<pasta>/revisoes/vN.md`, onde N é o próximo número depois da última revisão existente.

## Formato de `revisoes/vN.md`

```markdown
# Revisão vN: <título ou nome da pasta>

- **Data:** AAAA-MM-DD
- **Versão revisada:** <status do frontmatter> + hash do último commit que alterou o video.md, se houver

## Pendências da revisão anterior

<Para cada apontamento da revisão anterior: número, título curto e estado: **resolvido**, **parcialmente resolvido** ou **pendente**, com uma linha explicando o porquê. Na v1: "Primeira revisão, sem pendências anteriores.">

## Resultado das checagens

<Uma linha: quantos erros e avisos; os erros viram apontamentos abaixo.>

## Apontamentos

### 1. <título curto>
- **Trecho:** "<citação literal do roteiro, para o autor achar no texto>"
- **Cena:** <NomeDaClasse> (Narração | Visual)
- **Gravidade:** bloqueante | importante | sugestão
- **Problema:** <o que está errado ou falta, e por quê>
- **Pista:** <pergunta ou direção, nunca a resposta pronta>
- **Fonte:** <link, quando houver; "não verificado" quando for o caso>

## Cortes

<Quais cenas se sustentam sozinhas em 9:16 e por quê; quais não se sustentam e o que falta (como pergunta ou pista). Comentário sobre o cortes.md, se houver.>

## Perguntas de estudo

<3 a 5 perguntas para o autor responder antes de reescrever.>

## Fontes para estudar

<Opcional: lista consolidada das fontes citadas e de leituras de apoio.>

## Checklist

- [ ] Nenhum apontamento bloqueante aberto (<quantos e quais números>)
- [ ] Gancho nos primeiros 30 segundos
- [ ] Toda cena com **Narração** e **Visual**
- [ ] Notação e termos iguais aos do artigo e da série
- [ ] `./run.sh check` sem erros
- [ ] <itens específicos deste vídeo>
```

Gravidade:

- **bloqueante:** erro conceitual ou factual, afirmação falsa, visual que ensina algo errado, cena prometida que não existe. Impede sair de `em-revisao`.
- **importante:** prejudica a compreensão, o ritmo ou a coerência, mas não está errado.
- **sugestão:** melhoria de estilo, ritmo ou conteúdo opcional.

Um vídeo só passa de `em-revisao` para `animando` sem nenhum apontamento `bloqueante` aberto.

## Ao terminar

1. Mostre ao autor um resumo curto: quantos apontamentos por gravidade, quais pendências da revisão anterior seguem abertas, quais cenas parecem boas para cortes e o caminho do arquivo criado.
2. Se o roteiro usar notação ou termo diferente do artigo ou da série, liste as diferenças e **pergunte** como o autor quer resolver. Não edite nada no repositório `articles`.

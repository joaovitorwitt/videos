---
name: novo-video
description: Cria a pasta de um novo vídeo (_<ano>/<nome_curto>/ com video.md e cortes.md dos templates, cenas.py só com os imports, assets/ e revisoes/), opcionalmente ligado a um artigo do repositório articles. Use quando o usuário quiser começar um vídeo novo.
argument-hint: "<título>" [<caminho do artigo, ex.: _2026/axiomas>]
---

# Novo vídeo

Argumentos: **título** (obrigatório) e, opcionalmente, o **caminho de um artigo** no repositório `articles` (ex.: `_2026/axiomas`). Se faltar o título, pergunte. Se o autor passar só o artigo, use o título do artigo.

## Passos

1. **Artigo (se houver):** leia o frontmatter do `artigo.md` do caminho informado, nesta ordem:
   - `../articles/<caminho>/artigo.md`, se a pasta `../articles` existir;
   - senão, pelo GitHub: `gh api repos/joaovitorwitt/articles/contents/<caminho>/artigo.md -H "Accept: application/vnd.github.raw"` (ou `https://raw.githubusercontent.com/joaovitorwitt/articles/main/<caminho>/artigo.md`).

   Pegue `titulo` e `serie`. Se o artigo não existir, pare e avise. Se o `titulo` do artigo estiver vazio, use o título passado como argumento e avise o autor.
2. **Nome curto:**
   - com artigo: use o **mesmo nome curto** da pasta do artigo (a última parte do caminho, ex.: `axiomas`);
   - sem artigo: derive do título um nome em snake_case, sem acentos e sem artigos ou preposições desnecessários (ex.: "Por que 0,999... = 1" → `zero_virgula_nove`). Mostre o nome ao autor e aceite outro se ele preferir.
3. **Ano:** use o ano atual (`_<AAAA>`). Crie a pasta do ano se não existir. O ano do vídeo pode ser diferente do ano do artigo.
4. **Conflito:** se `_<AAAA>/<nome_curto>/` já existir, pare e avise.
5. **Criar:**
   - `video.md` a partir de `_templates/video.md`, preenchendo `titulo`, `artigo` (o caminho, ou vazio), `serie` (a do artigo, ou vazio) e `status: ideia`. Os outros campos ficam como no template.
   - `cortes.md`: cópia de `_templates/cortes.md`.
   - `cenas.py` com só os imports:

     ```python
     from manim import *

     from estilo import *
     ```
   - `assets/.gitkeep` e `revisoes/.gitkeep`.
6. **Conferir:** rode `./run.sh check _<AAAA>/<nome_curto>` e mostre o resultado (deve sair sem erros).
7. **Resumo:** mostre os caminhos criados e o frontmatter preenchido.

**Não escreva roteiro, cenas nem cortes.** O corpo do `video.md` fica só com o comentário do template; o `cenas.py`, só com os imports.

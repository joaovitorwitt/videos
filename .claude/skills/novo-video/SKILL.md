---
name: novo-video
description: Cria a pasta de um novo vídeo com ./run.sh new_video (video.md, plano.md, cenas.py e cortes.md dos templates, e assets/) e, se houver artigo de origem, preenche titulo, artigo e serie do frontmatter. Use quando o usuário quiser começar um vídeo novo, inclusive a partir de um artigo.
argument-hint: <nome_da_pasta> [<caminho do artigo, ex.: _2026/axiomas>]
---

# Novo vídeo

Argumentos: **nome da pasta** (snake_case, sem acentos) e, opcionalmente, o **caminho de um artigo** no repositório `articles` (ex.: `_2026/axiomas`). Se vier só o artigo, use o mesmo nome da pasta dele. Se não vier nada, pergunte.

## Passos

1. **Criar a pasta** no ano atual:

   ```sh
   ./run.sh new_video _<AAAA> <nome_da_pasta>
   ```

   O comando copia `video.md`, `plano.md`, `cenas.py` e `cortes.md` de `_templates/` e cria `assets/.gitkeep`. Se a pasta já existir, ele para com erro: avise o autor.
2. **Artigo (se houver):** leia o frontmatter do `artigo.md`, por `../articles/<caminho>/artigo.md` ou, se não existir, pelo GitHub (`https://raw.githubusercontent.com/joaovitorwitt/articles/main/<caminho>/artigo.md`). No `video.md` criado, preencha `titulo` (o do artigo; se estiver vazio, deixe vazio e avise), `artigo` com o caminho e `serie` com a série do artigo. Não mude mais nada.
3. **Conferir:** `./run.sh check _<AAAA>/<nome_da_pasta>`.
4. **Resumo:** mostre a pasta criada e o frontmatter.
5. **Próximo passo (se houver artigo):** pergunte se o vídeo segue o artigo. Se sim, siga a seção "Vídeo que segue o artigo" do `CLAUDE.md`: proponha o `plano.md` e espere a aprovação antes de animar.

**Não escreva no corpo do `video.md`** (o roteiro é do autor) e não anime nada antes de o plano ser aprovado.

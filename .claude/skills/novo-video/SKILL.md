---
name: novo-video
description: Cria a pasta de um novo vídeo (_<ano>/<nome_curto>/ com video.md e cortes.md dos templates, cenas.py só com os imports e assets/), opcionalmente ligado a um artigo do repositório articles. Use quando o usuário quiser começar um vídeo novo.
argument-hint: "<título>" [<caminho do artigo, ex.: _2026/axiomas>]
---

# Novo vídeo

Argumentos: **título** e, opcionalmente, o **caminho de um artigo** no repositório `articles` (ex.: `_2026/axiomas`). Se não vier nem título nem artigo, pergunte.

O trabalho é feito pelo `./run.sh new_video` (`scripts/novo_video.py`); a skill só escolhe os argumentos e confere o resultado.

## Passos

1. **Nome curto:**
   - com artigo: o script usa o mesmo nome curto da pasta do artigo (ex.: `axiomas`);
   - sem artigo: o script deriva do título um nome em snake_case, sem acentos e sem artigos ou preposições (ex.: "Frações e porcentagem" → `fracoes_porcentagem`). Antes de rodar, mostre ao autor o nome que vai sair e, se ele preferir outro, passe `--nome <nome>`.
2. **Criar:**

   ```sh
   ./run.sh new_video "<título>"                        # sem artigo
   ./run.sh new_video "<título>" --artigo <caminho>     # com artigo (o título do artigo tem prioridade)
   ./run.sh new_video --artigo <caminho>                # com artigo, usando o título dele
   ```

   O script lê o frontmatter do artigo por `../articles` ou pelo GitHub, preenche `titulo`, `artigo`, `serie` e `status: ideia`, cria `video.md`, `cortes.md`, `cenas.py` (só os imports) e `assets/.gitkeep` em `_<ano atual>/<nome_curto>/` e roda as checagens. Ele para com erro se a pasta já existir ou se o artigo não for encontrado.
3. **Resumo:** mostre os caminhos criados, o frontmatter preenchido e o resultado das checagens. Se o título ficou vazio (artigo ainda sem título), avise.

**Não escreva roteiro, cenas nem cortes.** O roteiro é do autor (ver `CLAUDE.md`).

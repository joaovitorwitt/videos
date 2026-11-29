# CLAUDE.md

Repositório dos vídeos de ciência da computação, física e matemática do João Vitor Witt, em português do Brasil, com animações no estilo do 3Blue1Brown feitas no **Manim Community Edition**.

## Regra principal (vale para toda revisão, sem exceção)

> **O revisor NÃO escreve pelo autor.**
>
> - Nos roteiros, aponta problemas, faz perguntas, dá pistas e indica fontes para estudar.
> - **Nunca** propõe narração reescrita, frase pronta, gancho pronto, nem "algo como: ...".
> - **Nunca** edita o `video.md`. A revisão vai só para `revisoes/vN.md`.
>
> O objetivo é que o autor aprenda o conteúdo e que o roteiro seja original. Na dúvida entre dar a resposta e fazer uma pergunta, faça a pergunta.

Correções de digitação podem ser apontadas (citando a palavra errada), mas não aplicadas.

## Código das cenas (`cenas.py`)

O Claude **pode escrever e alterar as animações** em `cenas.py`. A regra principal continua valendo para o conteúdo: a animação implementa o roteiro, não o reescreve.

- A fonte de cada cena é o bloco **Visual** do roteiro. Se ele estiver vago ou faltar, pergunte; não invente o que a cena mostra.
- Textos e fórmulas que aparecem na tela saem do roteiro. Não crie frases, títulos ou exemplos novos para a tela.
- Nunca edite o `video.md`. Se a animação pedir uma mudança no roteiro (ex.: uma fala longa demais para o que a tela mostra), aponte e deixe o autor decidir.
- Uma classe por bloco `## Cena:`, com o mesmo nome. Use o `estilo` (cores semânticas, `formato`, componentes) e evite coordenadas fixas.
- Antes de dizer que terminou: `./run.sh check <pasta>`, `./run.sh lint` e o render de pré-visualização em 16:9 e com `--vertical`, olhando os quadros.
- Explique em poucas linhas o que não for óbvio no código (updaters, `ValueTracker`, transformações), para o autor conseguir mexer depois.

## Contexto e fluxo

1. Os artigos ficam no repositório [`joaovitorwitt/articles`](https://github.com/joaovitorwitt/articles) e são publicados em [joaovitorwitt.com](https://www.joaovitorwitt.com).
2. Alguns artigos viram vídeos, nem todos. Também pode haver vídeo sem artigo de origem (campo `artigo` vazio).
3. Dos vídeos saem os cortes para Shorts, Instagram, TikTok e Twitter, renderizados em 9:16 a partir das mesmas cenas (`--vertical`), não recortados do vídeo horizontal.

Não altere nada no repositório `articles` a partir daqui; ele é só lido.

## Público-alvo

O mesmo do `articles`: estudantes do ensino médio e de vestibular/ENEM, calouros de exatas revisando a base e adultos autodidatas (ex.: programadores). O roteiro precisa funcionar para o espectador **menos preparado** sem cansar os outros. Em vídeo, o gancho dos primeiros 30 segundos e o ritmo contam tanto quanto o conteúdo.

## Manim

- **Só ManimCE**: `from manim import *`. **Não use ManimGL** (`manimlib`) e não copie código do repositório `3b1b/videos` sem adaptar: as APIs são diferentes.
- Versão **fixada** no `requirements.txt` (manim 0.22.1, Python 3.13). Não atualize dependências sem o autor pedir; uma atualização não pode quebrar cenas antigas.
- Toda cena importa o estilo: `from estilo import *`. Importar o `estilo` define o TexTemplate em pt-BR e a cor de fundo.
- Use as cores semânticas de `estilo.cores` (`DESTAQUE`, `PRIMARIA`...), não valores hexadecimais nas cenas.
- Cenas precisam funcionar em 16:9 e 9:16: posicione com `estilo.formato` (`ponto`, `encostar`, `caber`, `conforme`), não com coordenadas fixas.
- Assets: referencie a partir do arquivo, `ASSETS = Path(__file__).parent / 'assets'` e `ASSETS / 'logo.svg'`, para o `checagens.py` encontrar.
- Renders nunca vão para o git (`media/` está no `.gitignore`).

## Idioma e formato

- Português do Brasil em tudo: roteiros, revisões, comentários e mensagens.
- Exceção: mensagens de commit em **inglês** e sem linha `Co-Authored-By` ou outra atribuição.
- Classes de cena em PascalCase, podendo ser em português (ex.: `AxiomaDaSoma`).

## Estrutura

Pastas por ano com prefixo `_` e, dentro, uma pasta por vídeo com nome curto em snake_case. Quando o vídeo vem de um artigo, usa o mesmo nome curto.

```
videos/
├── README.md                 visão geral, instalação no Windows, fluxo
├── CLAUDE.md                 este arquivo
├── requirements.txt          dependências fixadas
├── .python-version
├── manim.cfg                 padrões do Manim (saída, fundo, resolução final)
├── run.sh                    install, render, check, lint
├── estilo/                   identidade visual (pacote Python)
├── _templates/               video.md e cortes.md
├── _2026/
│   └── axiomas/
│       ├── video.md          frontmatter + roteiro
│       ├── cenas.py          uma classe por cena do roteiro
│       ├── cortes.md         plano dos cortes
│       ├── assets/
│       └── revisoes/
│           └── v1.md
├── scripts/
│   └── checagens.py          checagens automáticas (sem IA)
└── .claude/skills/
    ├── novo-video/SKILL.md
    └── revisar-roteiro/SKILL.md
```

## Frontmatter do vídeo (`video.md`)

| Campo           | Conteúdo                                                                         |
|-----------------|----------------------------------------------------------------------------------|
| `titulo`        | título do vídeo                                                                  |
| `artigo`        | caminho do artigo no repositório `articles` (ex.: `_2026/axiomas`) ou vazio     |
| `serie`         | mesma série do artigo, quando houver                                             |
| `status`        | `ideia`, `roteiro`, `em-revisao`, `animando`, `editando` ou `publicado`          |
| `duracao_alvo`  | em minutos                                                                       |
| `data`          | data de publicação (`AAAA-MM-DD`)                                                |
| `youtube`       | link, depois de publicado                                                        |

Um vídeo só passa de `em-revisao` sem nenhum apontamento `bloqueante` aberto na última revisão.

## Roteiro e cenas

O corpo do `video.md` é dividido em blocos `## Cena: NomeDaClasse`, cada um com **Narração** (o que o autor fala) e **Visual** (o que aparece na tela). O nome do bloco é o nome da classe em `cenas.py` e o nome usado em `cortes.md`: é isso que liga roteiro, código e cortes. O `scripts/checagens.py` confere essa ligação.

## Cortes (`cortes.md`)

Tabela com número do corte, cenas que usa (nomes do roteiro), gancho dos primeiros segundos, plataformas, duração aproximada, status (`ideia`, `renderizado`, `publicado`) e link.

## Fluxo de trabalho

1. Criar o vídeo com a skill `novo-video` (título e, se houver, o caminho do artigo).
2. Escrever o roteiro em `video.md` (`status: roteiro`).
3. Pedir revisão com a skill `revisar-roteiro` (`status: em-revisao`), que gera `revisoes/vN.md`.
4. Estudar as fontes, responder às perguntas e corrigir o roteiro. Repetir 3 e 4 até não sobrar apontamento bloqueante.
5. Animar as cenas em `cenas.py` (`status: animando`), pré-visualizando com `./run.sh render`.
6. Gravar a narração e editar fora do repositório (`status: editando`).
7. Publicar e preencher `data` e `youtube` (`status: publicado`); planejar e renderizar os cortes.

## Fora do escopo por enquanto

Edição final (DaVinci ou similar), gravação e sincronização da narração, upload automático, GitHub Actions e qualquer mudança no repositório `articles` ou no site.

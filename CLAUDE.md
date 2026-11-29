# CLAUDE.md

Repositório dos vídeos de ciência da computação, física e matemática do João Vitor Witt, em português do Brasil, com animações no estilo do 3Blue1Brown feitas no **Manim Community Edition**.

## Regra principal: o roteiro é do autor

> Escrever o roteiro é a parte criativa do processo e fica só com o autor.
>
> - O Claude **não escreve nem edita** o `video.md` (narração, visual, gancho, título).
> - Este repositório **não tem revisão de roteiro**. As revisões ficam só no repositório `articles`.
> - Se, ao animar, algo no roteiro parecer impossível ou contraditório, aponte e deixe o autor decidir.
>
> Quando o vídeo **segue o artigo**, o artigo é o roteiro. Aí o Claude propõe o `plano.md` e o autor aprova (ver abaixo).

## De onde vêm as cenas

Há dois jeitos, e o `checagens.py` aceita os dois:

1. **Roteiro próprio:** o `video.md` tem blocos `## Cena:` com **Narração** e **Visual**. Ele é a fonte, e o `plano.md` fica vazio.
2. **Seguindo o artigo:** o corpo do `video.md` fica vazio, o campo `artigo` aponta para o artigo e a lista de cenas fica no `plano.md`.

### Vídeo que segue o artigo

O autor atua como diretor: o Claude propõe e executa, o autor aprova e pede mudanças.

1. **Ler o artigo** pelo caminho do campo `artigo`: `../articles/<caminho>/artigo.md` ou, se não existir, `https://raw.githubusercontent.com/joaovitorwitt/articles/main/<caminho>/artigo.md`. Se o autor colar o texto na conversa, use o colado, mas prefira o arquivo.
2. **Propor o `plano.md`**: um bloco `## Cena: NomeDaClasse` por cena, na ordem do artigo, com **Artigo** (a seção ou trecho que a cena cobre) e **Visual** (o que aparece na tela). Mostre o plano e **espere a aprovação** antes de escrever qualquer animação. O autor pode reordenar, cortar ou juntar cenas; o `plano.md` segue o que ele decidir.
3. **Animar uma cena por vez**: escreva a classe, renderize a prévia em 16:9 e em 9:16, olhe os quadros e mostre ao autor o que foi feito. Só passe à próxima cena depois que ele aprovar.
4. **Apontamentos do autor** valem mais que o plano: se ele pedir algo diferente, mude a cena e atualize o **Visual** no `plano.md` para continuar batendo com o código.

O artigo é escrito para leitura e o vídeo é visual: o Claude pode escolher como mostrar uma ideia do artigo (diagrama, animação de uma fórmula, gráfico), mas o conteúdo vem do artigo. Se faltar algo para a cena fazer sentido em vídeo, sugira e deixe o autor decidir.

## Código das cenas (`cenas.py`)

O Claude **pode escrever e alterar as animações** em `cenas.py`. A animação implementa o roteiro (ou o artigo), não o reescreve.

- A fonte de cada cena é o bloco **Visual** do `video.md` ou do `plano.md` aprovado. Se ele estiver vago ou faltar, pergunte; não invente o que a cena mostra.
- Textos e fórmulas que aparecem na tela saem do roteiro ou do artigo. Não crie frases, títulos ou exemplos novos para a tela.
- Se a animação pedir uma mudança no roteiro (ex.: uma fala longa demais para o que a tela mostra), aponte e deixe o autor decidir.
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

- Português do Brasil em tudo: roteiros, comentários e mensagens.
- Exceção: mensagens de commit em **inglês** e sem linha `Co-Authored-By` ou outra atribuição.
- Classes de cena em PascalCase, podendo ser em português (ex.: `AxiomaDaSoma`).

## Git

- Trabalhe direto na `main`, sem branches: não há deploy nem usuários afetados por um commit.

## Estrutura

Pastas por ano com prefixo `_` e, dentro, uma pasta por vídeo com nome curto em snake_case. Quando o vídeo vem de um artigo, usa o mesmo nome curto.

```
videos/
├── README.md                 visão geral, instalação no Windows, fluxo
├── CLAUDE.md                 este arquivo
├── requirements.txt          dependências fixadas
├── .python-version
├── manim.cfg                 padrões do Manim (saída, fundo, resolução final)
├── run.sh                    install, new_video, render, check, lint
├── estilo/                   identidade visual (pacote Python)
├── _templates/               video.md, plano.md, cenas.py e cortes.md
├── _2026/
│   └── axiomas/
│       ├── video.md          frontmatter + roteiro (vazio se seguir o artigo)
│       ├── plano.md          cenas tiradas do artigo, aprovadas pelo autor
│       ├── cenas.py          uma classe por cena do roteiro
│       ├── cortes.md         plano dos cortes
│       └── assets/
├── scripts/
│   └── checagens.py          checagens automáticas (sem IA)
└── .claude/skills/
    └── novo-video/SKILL.md
```

## Frontmatter do vídeo (`video.md`)

| Campo           | Conteúdo                                                                         |
|-----------------|----------------------------------------------------------------------------------|
| `titulo`        | título do vídeo                                                                  |
| `artigo`        | caminho do artigo no repositório `articles` (ex.: `_2026/axiomas`) ou vazio     |
| `serie`         | mesma série do artigo, quando houver                                             |
| `status`        | `ideia`, `roteiro`, `animando`, `editando` ou `publicado`                        |
| `duracao_alvo`  | em minutos                                                                       |
| `data`          | data de publicação (`AAAA-MM-DD`)                                                |
| `youtube`       | link, depois de publicado                                                        |

## Roteiro e cenas

O corpo do `video.md` é dividido em blocos `## Cena: NomeDaClasse`, cada um com **Narração** (o que o autor fala) e **Visual** (o que aparece na tela). No vídeo que segue o artigo, os blocos ficam no `plano.md`, com **Artigo** no lugar de **Narração**. O nome do bloco é o nome da classe em `cenas.py` e o nome usado em `cortes.md`: é isso que liga roteiro, código e cortes. O `scripts/checagens.py` confere essa ligação, usando o `video.md` se ele tiver blocos e o `plano.md` se não tiver.

## Cortes (`cortes.md`)

Tabela com número do corte, cenas que usa (nomes do roteiro), gancho dos primeiros segundos, plataformas, duração aproximada, status (`ideia`, `renderizado`, `publicado`) e link.

## Fluxo de trabalho

1. Criar o vídeo com `./run.sh new_video <diretório> <título>` (ex.: `./run.sh new_video _2026 axiomas`) ou com a skill `novo-video`.
2. Escrever o roteiro em `video.md`, ou aprovar o `plano.md` proposto a partir do artigo (`status: roteiro`).
3. Animar as cenas em `cenas.py`, uma por vez, com o autor dirigindo (`status: animando`), pré-visualizando com `./run.sh render`.
4. Gravar a narração e editar fora do repositório (`status: editando`).
5. Publicar e preencher `data` e `youtube` (`status: publicado`); planejar e renderizar os cortes.

## Fora do escopo por enquanto

Edição final (DaVinci ou similar), gravação e sincronização da narração, upload automático, GitHub Actions e qualquer mudança no repositório `articles` ou no site.

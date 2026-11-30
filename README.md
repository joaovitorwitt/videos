# videos

Vídeos de ciência da computação, física e matemática, em português do Brasil, com animações no estilo do 3Blue1Brown feitas no [Manim Community Edition](https://www.manim.community/) (`from manim import *`, **não** a ManimGL).

Alguns vídeos vêm de artigos do repositório [`articles`](https://github.com/joaovitorwitt/articles), publicados em [joaovitorwitt.com](https://www.joaovitorwitt.com). Dos vídeos saem os cortes para Shorts, Instagram, TikTok e Twitter. O roteiro é do autor: ou ele escreve no `video.md`, ou o vídeo segue o artigo, com um plano de cenas que o Claude propõe e o autor aprova. As regras para o Claude Code estão no [CLAUDE.md](CLAUDE.md).

## Organização

- `_<ano>/<nome_curto>/`: um vídeo por pasta, com `video.md` (frontmatter + roteiro), `plano.md` (cenas tiradas do artigo, quando não há roteiro), `cenas.py`, `cortes.md` e `assets/`.
- `estilo/`: identidade visual compartilhada (cores, TexTemplate em pt-BR, formato 16:9/9:16, componentes).
- `_templates/`: modelos de `video.md`, `plano.md`, `cenas.py` e `cortes.md`, copiados pelo `./run.sh new_video`.
- `scripts/checagens.py`: checagens automáticas, sem IA.
- `.claude/skills/`: a skill `novo-video` do Claude Code.

## Instalação no Windows (Git Bash)

Versões fixadas: **manim 0.22.1** com **Python 3.13** (o Manim 0.22.1 suporta Python 3.11 a 3.14; o 3.15 ainda não).

### 1. Python 3.13

Com o [Python install manager](https://docs.python.org/3/using/windows.html) (comando `py`):

```sh
py install 3.13
```

Ele convive com outras versões; o `run.sh install` cria o `.venv` com a versão do `.python-version`.

### 2. LaTeX (MiKTeX)

Necessário para `Tex` e `MathTex` (o `Text` funciona sem ele). A documentação do Manim 0.22.1 recomenda o [MiKTeX](https://miktex.org/download) no Windows:

```sh
winget install --id MiKTeX.MiKTeX --scope user
```

Depois, **abra um terminal novo** (para o PATH ser atualizado) e ative a instalação automática de pacotes:

```sh
initexmf --set-config-value=[MPM]AutoInstall=1
```

Com isso o MiKTeX baixa os pacotes que faltarem no primeiro render. Para instalar tudo de uma vez (útil para não depender da internet depois), estes são os pacotes que a [documentação do Manim 0.22.1](https://docs.manim.community/en/v0.22.1/installation/uv.html) lista, com os nomes do MiKTeX, mais o `babel-portuges` do `estilo/tex.py`:

```sh
for p in amsmath babel-english babel-portuges cbfonts-fd cm-super count1to ctex doublestroke \
         everysel fontspec frcursive fundus-calligra gnu-freefont jknappen mathastext microtype \
         multitoc physics preview prelim2e ragged2e relsize rsfs setspace standalone tipa \
         wasy wasysym xcolor xetex xkeyval; do
    miktex packages install "$p"
done
```

A lista da documentação usa nomes do TeX Live. No MiKTeX, `dvisvgm` e `latex-bin` não são pacotes (o `dvisvgm.exe` e o LaTeX já vêm na instalação) e `jknapltx` se chama `jknappen`. A mensagem "package is already installed" pode ser ignorada. Os essenciais para o template em pt-BR são `babel-portuges` (o nome é assim mesmo, sem o "e") e `cm-super` (fontes vetoriais para `\usepackage[T1]{fontenc}`).

O TeX Live também funciona: nele, os nomes da documentação do Manim valem como estão (`tlmgr install ...`), mais o `babel-portuges`.

### 3. O resto

- **FFmpeg não é necessário:** o Manim 0.22.1 grava os vídeos com o [PyAV](https://pypi.org/project/av/), que já vem com o FFmpeg embutido.
- **Cairo e Pango** vêm nos pacotes `pycairo` e `ManimPango`, que têm versão pronta para Windows.
- Se o `pip` pedir **Microsoft Visual C++** (acontece só quando falta versão pronta de algum pacote), instale o [Microsoft C++ Build Tools](https://visualstudio.microsoft.com/visual-cpp-build-tools/) com a carga "Desktop development with C++", como indica a documentação do Manim.

### 4. Dependências do projeto

```sh
./run.sh install
```

Cria o `.venv` (se não existir), instala o `requirements.txt` e registra a raiz do repositório no `.venv` (arquivo `videos.pth`), para `from estilo import ...` funcionar de qualquer pasta.

Para conferir o ambiente (Manim, LaTeX e dvisvgm):

```sh
source .venv/Scripts/activate
manim checkhealth
```

## Uso

```sh
./run.sh new_video <diretório> <título>     # cria <diretório>/<título>/ com os templates
./run.sh render <pasta> <Cena>               # pré-visualização rápida, 854x480 a 15 fps
./run.sh render <pasta> <Cena> --alta        # qualidade final, 1920x1080 a 60 fps (manim.cfg)
./run.sh render <pasta> <Cena> --vertical    # 9:16 para os cortes (480x854; com --alta, 1080x1920)
./run.sh completo <pasta> [--alta] [--vertical]  # todas as cenas, na ordem do roteiro, num mp4 só
./run.sh check <pasta>                       # scripts/checagens.py
./run.sh lint                                # ruff
```

`<pasta>` é a pasta do vídeo (usa o `cenas.py` dela) ou um arquivo `.py`. Os vídeos saem em `media/<pasta>/horizontal/...` ou `media/<pasta>/vertical/...`, fora do git.

Para rodar o `manim` direto, faça isso **a partir da raiz do repositório** (o Manim lê o `manim.cfg` do diretório atual), com o `.venv` ativo (`source .venv/Scripts/activate`):

```sh
manim -ql _2026/axiomas/cenas.py NomeDaCena
```

### Cenas que funcionam em 16:9 e 9:16

No `--vertical` o quadro tem 8 unidades de altura e só 4,5 de largura (no 16:9, 14,2). Coordenadas fixas como `.shift(5 * LEFT)` saem do quadro. Use `estilo.formato`:

```python
from manim import *

from estilo import *


class Exemplo(Scene):
    def construct(self):
        titulo = encostar(Tex('Axiomas da soma', color=DESTAQUE), UP)
        formula = caber(MathTex(r'a + b = b + a'))
        grupo = VGroup(Circle(color=PRIMARIA), Square(color=SECUNDARIA)).arrange(
            lado_a_lado(), buff=1
        )
        texto = Text('olá', font_size=conforme(48, 36))
```

Assets: `ASSETS = Path(__file__).parent / 'assets'` e `SVGMobject(ASSETS / 'logo.svg')`, para funcionar de qualquer diretório e para o `checagens.py` conferir que o arquivo existe.

## Fluxo

1. **Criar:** `./run.sh new_video _2026 axiomas` cria `_2026/axiomas/` com `video.md`, `plano.md`, `cenas.py`, `cortes.md` e `assets/` copiados de `_templates/`. O título vira o nome da pasta como foi digitado (sem acentos, em snake_case). Os campos do frontmatter você preenche à mão; no Claude Code, a skill `/novo-video` cria a pasta e preenche `titulo`, `artigo` e `serie` a partir de um artigo.
2. **Cenas**, de um destes dois jeitos:
   - **Roteiro próprio:** escrever o `video.md` em blocos `## Cena: NomeDaClasse`, cada um com **Narração** e **Visual**.
   - **Seguindo o artigo:** o Claude lê o artigo e propõe o `plano.md` (blocos `## Cena:` com **Artigo** e **Visual**); o autor ajusta e aprova antes de qualquer animação.
3. **Animar:** uma classe por cena em `cenas.py`, uma cena por vez. O Claude renderiza a prévia em 16:9 e 9:16, o autor dirige (aponta o que mudar) e só se passa à próxima cena depois da aprovação.
4. **Gravar e editar** fora do repositório; renderizar as cenas com `--alta`.
5. **Publicar:** preencher `data` e `youtube`, `status: publicado`.
6. **Cortes:** planejar em `cortes.md` e renderizar as cenas com `--vertical --alta`.

## Checagens

```sh
./run.sh check _2026/axiomas
```

Verifica o frontmatter e o `status`, se cada `## Cena:` tem classe em `cenas.py` (e vice-versa), se as cenas de `cortes.md` existem, se os arquivos de `assets/` citados em `cenas.py` existem e se sobrou algum lembrete (`TODO`, `(exemplo)`, `(adicionar visual)`). Sai com código 1 se encontrar erro.

## Atualizar o Manim

As versões ficam fixadas no `requirements.txt` para uma atualização não quebrar cenas antigas. Para atualizar: trocar as versões, rodar `./run.sh install` e renderizar de novo as cenas dos vídeos antigos antes de commitar.

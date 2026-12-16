# videos

Vídeos de ciência da computação, física e matemática, em português do Brasil, com animações no estilo do 3Blue1Brown feitas no [Manim Community Edition](https://www.manim.community/) (`from manim import *`, **não** a ManimGL).

Alguns vídeos vêm de artigos do repositório [`articles`](https://github.com/joaovitorwitt/articles), publicados em [joaovitorwitt.com](https://www.joaovitorwitt.com). Dos vídeos saem os cortes para Shorts, Instagram, TikTok e Twitter. O roteiro é do autor: ou ele escreve no `video.md`, ou o vídeo segue o artigo, com um plano de cenas que o Claude propõe e o autor aprova. As regras para o Claude Code estão no [CLAUDE.md](CLAUDE.md).

## Organização

- `_<ano>/<nome_curto>/`: um vídeo por pasta, com `video.md` (frontmatter + roteiro), `plano.md` (cenas tiradas do artigo, quando não há roteiro), `cenas.py`, `cortes.md` e `assets/`.
- `estilo/`: identidade visual compartilhada (cores, TexTemplate em pt-BR, formato 16:9/9:16, componentes), as peças de tela comuns aos vídeos (`pecas.py`: cabeçalho, notas, fórmulas, reta, enunciados), as legendas-guia e a cena `Video` que junta as partes.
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

## Instalação no WSL2 (Ubuntu 24.04)

Use quando o Windows bloquear o Manim (em 12/2026, o Smart App Control bloqueou uma DLL do `manimpango`). Clone o repositório na pasta do Linux, não em `/mnt/c`, que é bem mais lento; o `.venv` do Linux fica separado do `.venv` do Windows.

```sh
sudo apt-get update
sudo apt-get install -y software-properties-common
sudo add-apt-repository -y ppa:deadsnakes/ppa   # o Ubuntu 24.04 não traz o Python 3.13
sudo apt-get install -y python3.13 python3.13-venv python3.13-dev build-essential pkg-config git \
  libcairo2-dev libpango1.0-dev fontconfig texlive texlive-latex-extra texlive-fonts-extra \
  texlive-fonts-recommended texlive-science texlive-xetex texlive-lang-portuguese \
  texlive-lang-english texlive-lang-greek dvisvgm cm-super tipa
```

A fonte dos textos é a Georgia, que vem com o Windows. Copie para o Linux (o arquivo não vai para o git):

```sh
mkdir -p ~/.local/share/fonts/windows
cp /mnt/c/Windows/Fonts/georgia*.ttf ~/.local/share/fonts/windows/
fc-cache -f
fc-match Georgia   # deve mostrar georgia.ttf
```

Depois, na pasta do repositório:

```sh
./run.sh install
source .venv/bin/activate
manim checkhealth
```

## Uso

```sh
./run.sh new_video <diretório> <título>     # cria <diretório>/<título>/ com os templates
./run.sh render <pasta>                      # o vídeo inteiro, pré-visualização: 854x480 a 15 fps
./run.sh render <pasta> --alta               # o vídeo inteiro em qualidade final: 1920x1080 a 60 fps (manim.cfg)
./run.sh render <pasta> --legenda            # também gera uma cópia com as legendas-guia na tela
./run.sh render <pasta> <Parte>              # só uma parte, para um teste rápido
./run.sh check <pasta>                       # scripts/checagens.py
./run.sh lint                                # ruff
./run.sh test                                # testes em tests/ (não precisam do Manim)
```

`<pasta>` é a pasta do vídeo (usa o `cenas.py` dela) ou um arquivo `.py`. O vídeo inteiro sai em `media/<pasta>/<nome>_<qualidade>.mp4` (ex.: `media/_2026/axiomas/axiomas_480p15.mp4`), com o `.srt` e, com `--legenda`, o `_legendado.mp4` ao lado, fora do git. (Existe também `--vertical`, para os cortes em 9:16, que só são feitos depois do vídeo longo pronto.)

Para rodar o `manim` direto, faça isso **a partir da raiz do repositório** (o Manim lê o `manim.cfg` do diretório atual), com o `.venv` ativo (`source .venv/Scripts/activate`):

```sh
python -m manim -ql _2026/axiomas/cenas.py Video
```

### Um vídeo, uma cena

O vídeo é renderizado inteiro, como uma cena só, para não perder continuidade. Cada bloco `## Cena:` do roteiro é uma **parte**: uma classe que herda de `Parte`. No fim do `cenas.py`, a cena `Video` roda todas as partes na ordem do arquivo:

```python
from manim import *

from estilo import *


class Abertura(Parte):
    def construct(self):
        titulo = encostar(Tex('Axiomas da soma', color=DESTAQUE), UP)
        self.play(Write(titulo))
        ...


class Contar(Parte):
    def construct(self):
        self.play(...)


class Video(VideoCompleto):
    pass
```

Adicionar, mudar ou reordenar o vídeo é mexer nas partes. O Manim reaproveita o cache das animações que não mudaram, então renderizar o vídeo inteiro depois de uma mudança pequena é rápido. No fim do render, o terminal mostra onde cada parte começa (no formato dos capítulos do YouTube).

O vídeo longo é só 16:9. Mesmo assim, posicione com `estilo.formato` (`ponto`, `encostar`, `caber`, `conforme`) em vez de coordenadas fixas: fica mais fácil de ajustar e deixa o caminho aberto para os cortes em 9:16.

### Legendas-guia para gravar a narração

Quando o autor pede, as partes ganham legendas-guia: um esboço do que falar em cada momento, que **não entra no vídeo final**. Elas ficam no `cenas.py`, antes da animação que a fala acompanha:

```python
legenda(self, 'Pra escrever 23, eles desenhavam dois arcos e três traços.')
self.play(...)
```

A animação espera a fala: antes da próxima legenda e antes de qualquer `FadeOut`, a cena faz um `wait` até a fala caber no tempo (2,8 palavras por segundo, ritmo de conversa); e um `wait` do código nunca passa do fim da fala, para não sobrar tempo morto. O `Video.mp4` continua sem legenda; o Manim grava as falas no `Video.srt`, e `./run.sh render <pasta> --legenda` gera o `<nome>_<qualidade>_legendado.mp4`, com a legenda desenhada na tela, para gravar a narração olhando para ela.

Assets: `ASSETS = Path(__file__).parent / 'assets'` e `SVGMobject(ASSETS / 'logo.svg')`, para funcionar de qualquer diretório e para o `checagens.py` conferir que o arquivo existe.

## Fluxo

1. **Criar:** `./run.sh new_video _2026 axiomas` cria `_2026/axiomas/` com `video.md`, `plano.md`, `cenas.py`, `cortes.md` e `assets/` copiados de `_templates/`. O título vira o nome da pasta como foi digitado (sem acentos, em snake_case). Os campos do frontmatter você preenche à mão; no Claude Code, a skill `/novo-video` cria a pasta e preenche `titulo`, `artigo` e `serie` a partir de um artigo.
2. **Cenas**, de um destes dois jeitos:
   - **Roteiro próprio:** escrever o `video.md` em blocos `## Cena: NomeDaClasse`, cada um com **Narração** e **Visual**.
   - **Seguindo o artigo:** o Claude lê o artigo e propõe o `plano.md` (blocos `## Cena:` com **Artigo** e **Visual**); o autor ajusta e aprova antes de qualquer animação.
3. **Animar:** uma `Parte` por bloco `## Cena:` em `cenas.py`, dentro do vídeo único. O Claude renderiza o vídeo em 16:9, o autor dirige (aponta o que mudar) e só se passa à próxima parte depois da aprovação.
4. **Gravar e editar** fora do repositório; renderizar o vídeo com `--alta` (e, se houver legendas-guia, `--legenda` para gravar olhando para elas).
5. **Publicar:** preencher `data` e `youtube`, `status: publicado`.
6. **Cortes:** só depois do vídeo longo pronto; planejar em `cortes.md` e fazer em 9:16.

## Checagens

```sh
./run.sh check _2026/axiomas
```

Verifica o frontmatter e o `status`, se cada `## Cena:` tem uma `Parte` em `cenas.py` (e vice-versa, na mesma ordem), se as cenas de `cortes.md` existem, se os arquivos de `assets/` citados em `cenas.py` existem e se sobrou algum lembrete (`TODO`, `(exemplo)`, `(adicionar visual)`). Sai com código 1 se encontrar erro.

## Testes e CI

```sh
./run.sh test
```

Os testes (em `tests/`, com `unittest`) cobrem o ritmo das legendas-guia, o `checagens.py` e o `legendar.py`, sem precisar do Manim. O GitHub Actions roda o lint, os testes e o `checagens.py` de cada vídeo em todo PR e push na `main`; ele não renderiza nada.

O trabalho do Claude vai por issue, branch e PR, com merge quando o CI passa. O autor pode continuar trabalhando direto na `main`.

## Atualizar o Manim

As versões ficam fixadas no `requirements.txt` para uma atualização não quebrar cenas antigas. Para atualizar: trocar as versões, rodar `./run.sh install` e renderizar de novo os vídeos antigos antes de commitar.

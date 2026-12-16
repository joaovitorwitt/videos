#!/bin/bash

# Usa o .venv local sem precisar ativá-lo no shell antes.
# No Windows os executáveis do venv ficam em Scripts/, nos outros sistemas em bin/.
RAIZ="$(cd "$(dirname "$0")" && pwd)"
VENV="${RAIZ}/.venv"
for dir in "${VENV}/bin" "${VENV}/Scripts"; do
    if [[ -d ${dir} ]]; then
        PATH="${dir}:${PATH}"
        export PATH
    fi
done

# O Manim lê o manim.cfg do diretório atual.
cd "${RAIZ}" || exit 1

# Resoluções (largura,altura) e fps de cada modo.
PREVIA_HORIZONTAL="854,480"
PREVIA_VERTICAL="480,854"
PREVIA_FPS=15
FINAL_VERTICAL="1080,1920"   # a horizontal final vem do manim.cfg

uso() {
    echo "Uso:"
    echo "  ./run.sh install"
    echo "  ./run.sh new_video <diretório> <título>     (ex.: ./run.sh new_video _2026 axiomas)"
    echo "  ./run.sh render <pasta> [Parte] [--alta] [--legenda] [--vertical]"
    echo "      sem Parte, renderiza o vídeo inteiro (cena Video)"
    echo "  ./run.sh check <pasta>"
    echo "  ./run.sh lint"
    echo "  ./run.sh test"
}

case $1 in
    install)

    if [[ ! -d ${VENV} ]]; then
        versao="$(cat .python-version)"
        echo "Criando .venv com Python ${versao}"
        if command -v py >/dev/null; then
            py -V:"${versao}" -m venv "${VENV}" || exit 1
        else
            "python${versao}" -m venv "${VENV}" || exit 1
        fi
        for dir in "${VENV}/bin" "${VENV}/Scripts"; do
            [[ -d ${dir} ]] && PATH="${dir}:${PATH}"
        done
    fi
    python -m pip install --upgrade pip || exit 1
    python -m pip install -r requirements.txt || exit 1

    # Põe a raiz do repositório no sys.path do venv, para "from estilo import ..."
    # funcionar de qualquer pasta de vídeo, pelo run.sh ou com manim rodado direto.
    raiz_python="$(pwd -W 2>/dev/null || pwd)"
    site="$(python -c 'import sysconfig; print(sysconfig.get_paths()["purelib"])')"
    echo "${raiz_python}" > "${site}/videos.pth"
    echo "Pronto. Raiz registrada em ${site}/videos.pth"

    ;;

    render)

    alvo="${2%/}"
    if [[ -z ${alvo} ]]; then
        uso
        exit 1
    fi
    # A cena padrão é o vídeo inteiro; uma Parte sozinha serve só para teste rápido.
    cena=Video
    opcoes=("${@:3}")
    if [[ -n $3 && $3 != --* ]]; then
        cena="$3"
        opcoes=("${@:4}")
    fi
    if [[ -d ${alvo} ]]; then
        arquivo="${alvo}/cenas.py"
        saida="media/${alvo}"
    else
        arquivo="${alvo}"
        saida="media/${alvo%.py}"
    fi
    if [[ ! -f ${arquivo} ]]; then
        echo "Arquivo não encontrado: ${arquivo}"
        exit 1
    fi

    alta=0
    vertical=0
    legenda=0
    for opcao in "${opcoes[@]}"; do
        case ${opcao} in
            --alta) alta=1 ;;
            --vertical) vertical=1 ;;
            --legenda) legenda=1 ;;
            *) echo "Opção desconhecida: ${opcao}"; uso; exit 1 ;;
        esac
    done

    # O Manim grava em <saída>/videos/<arquivo>/<altura>p<fps>/<Cena>.mp4.
    args=()
    if (( vertical )); then
        saida="${saida}/vertical"
        if (( alta )); then
            args+=(-r "${FINAL_VERTICAL}")
            qualidade="${FINAL_VERTICAL#*,}p60"
        else
            args+=(-r "${PREVIA_VERTICAL}" --fps "${PREVIA_FPS}")
            qualidade="${PREVIA_VERTICAL#*,}p${PREVIA_FPS}"
        fi
    else
        saida="${saida}/horizontal"
        if (( alta )); then
            qualidade="1080p60"   # do manim.cfg
        else
            args+=(-r "${PREVIA_HORIZONTAL}" --fps "${PREVIA_FPS}")
            qualidade="${PREVIA_HORIZONTAL#*,}p${PREVIA_FPS}"
        fi
    fi

    # "python -m manim" em vez do manim.exe do venv, que o Windows às vezes bloqueia.
    python -m manim render "${args[@]}" --media_dir "${saida}" "${arquivo}" "${cena}" || exit 1

    # O Manim grava num caminho fundo; o vídeo inteiro é copiado para a pasta do vídeo
    # (ex.: media/_2026/axiomas/axiomas_480p15.mp4), com nome fácil de achar.
    video="${saida}/videos/$(basename "${arquivo}" .py)/${qualidade}/${cena}.mp4"
    if [[ ${cena} == Video ]]; then
        final="$(dirname "${saida}")/$(basename "$(dirname "${saida}")")_${qualidade}"
        cp "${video}" "${final}.mp4" || exit 1
        [[ -f ${video%.mp4}.srt ]] && cp "${video%.mp4}.srt" "${final}.srt"
    else
        final="${video%.mp4}"
    fi
    echo "Vídeo: ${final}.mp4"
    if (( legenda )); then
        # Cópia com as legendas-guia na tela, para gravar a narração (não é o vídeo final).
        python scripts/legendar.py "${final}.mp4" "${final}.srt" "${final}_legendado.mp4" || exit 1
    fi

    ;;

    new_video)

    if [[ -z $2 || -z $3 ]]; then
        uso
        exit 1
    fi
    pasta="${2%/}/$3"
    if [[ -e ${pasta} ]]; then
        echo "Já existe: ${pasta}"
        exit 1
    fi
    mkdir -p "${pasta}/assets" || exit 1
    touch "${pasta}/assets/.gitkeep"
    cp _templates/video.md _templates/plano.md _templates/cortes.md _templates/cenas.py "${pasta}/" || exit 1
    echo "Criado ${pasta}/ (video.md, plano.md, cenas.py, cortes.md, assets/)"

    ;;

    check)

    if [[ -z $2 ]]; then
        uso
        exit 1
    fi
    python scripts/checagens.py "$2"

    ;;

    lint)

    ruff check . && ruff format --check .

    ;;

    test)

    python -m unittest discover -s tests -v

    ;;

    *)
        uso
        exit 1
    ;;
esac

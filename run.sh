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
    echo "  ./run.sh render <pasta ou arquivo .py> <Cena> [--alta] [--vertical]"
    echo "  ./run.sh check <pasta>"
    echo "  ./run.sh lint"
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
    cena="$3"
    if [[ -z ${alvo} || -z ${cena} ]]; then
        uso
        exit 1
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
    for opcao in "${@:4}"; do
        case ${opcao} in
            --alta) alta=1 ;;
            --vertical) vertical=1 ;;
            *) echo "Opção desconhecida: ${opcao}"; uso; exit 1 ;;
        esac
    done

    args=()
    if (( vertical )); then
        saida="${saida}/vertical"
        if (( alta )); then
            args+=(-r "${FINAL_VERTICAL}")
        else
            args+=(-r "${PREVIA_VERTICAL}" --fps "${PREVIA_FPS}")
        fi
    else
        saida="${saida}/horizontal"
        if (( ! alta )); then
            args+=(-r "${PREVIA_HORIZONTAL}" --fps "${PREVIA_FPS}")
        fi
    fi

    manim render "${args[@]}" --media_dir "${saida}" "${arquivo}" "${cena}"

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

    *)
        uso
        exit 1
    ;;
esac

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
    echo "  ./run.sh completo <pasta> [--alta] [--vertical]   (todas as cenas, na ordem, num mp4 só)"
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

    completo)

    # Renderiza todas as cenas na ordem do roteiro e junta num único mp4.
    # As cenas que não mudaram saem rápido, porque o Manim reaproveita o cache.
    pasta="${2%/}"
    if [[ ! -d ${pasta} ]]; then
        uso
        exit 1
    fi
    cenas="$(python scripts/completo.py cenas "${pasta}")" || exit 1

    alta=0
    vertical=0
    for opcao in "${@:3}"; do
        case ${opcao} in
            --alta) alta=1 ;;
            --vertical) vertical=1 ;;
            *) echo "Opção desconhecida: ${opcao}"; uso; exit 1 ;;
        esac
    done

    # O Manim grava em .../videos/cenas/<altura>p<fps>/; repete aqui as resoluções do render.
    if (( vertical )); then
        orientacao=vertical
        if (( alta )); then qualidade="${FINAL_VERTICAL#*,}p60"; else qualidade="${PREVIA_VERTICAL#*,}p${PREVIA_FPS}"; fi
    else
        orientacao=horizontal
        if (( alta )); then qualidade="1080p60"; else qualidade="${PREVIA_HORIZONTAL#*,}p${PREVIA_FPS}"; fi
    fi

    # No Windows o Python imprime as linhas com \r\n; o \r sobraria no nome da cena.
    cenas="${cenas//$'\r'/}"
    total=$(echo "${cenas}" | wc -l)
    log="media/${pasta}/completo.log"
    mkdir -p "media/${pasta}"
    n=0
    while read -r cena; do
        n=$((n + 1))
        echo "[${n}/${total}] ${cena}"
        # stdin vazio: se algo der errado, o Manim não fica esperando uma escolha.
        "$0" render "${pasta}" "${cena}" "${@:3}" < /dev/null > "${log}" 2>&1 || {
            echo "Falhou ao renderizar ${cena} (log em ${log})."
            exit 1
        }
    done <<< "${cenas}"

    nome="$(basename "${pasta}")"
    python scripts/completo.py juntar "${pasta}" \
        "media/${pasta}/${orientacao}/videos/cenas/${qualidade}" \
        "media/${pasta}/${orientacao}/${nome}_completo_${qualidade}.mp4"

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

"""Legendas-guia: o texto que o autor vai falar, sincronizado com a animação.

Elas não aparecem no vídeo: servem de esboço para gravar a narração. O Manim grava
as falas num .srt ao lado do mp4, e o `./run.sh render <pasta> --legenda` gera uma
cópia do vídeo com elas desenhadas na tela.

Uso em cenas.py, antes da animação que a fala acompanha:

    legenda(self, 'Pra escrever 23, eles desenhavam dois arcos e três traços.')
    self.play(...)

Cada legenda fica até a próxima chamada ou até o fim do vídeo.

Ritmo: a animação espera a fala. Antes da próxima legenda, e antes de qualquer
play com FadeOut (quando algo sai da tela), a cena faz um wait até a fala atual
caber no tempo, estimado em PALAVRAS_POR_SEGUNDO. Assim o que está na tela não
some no meio da explicação.

E a fala não espera a animação: com legendas ativas, um wait nunca passa do fim da
fala atual (só deixa um RESPIRO curto). As pausas do código, pensadas antes da
narração, não viram tempo morto em que o autor teria de ficar calado.
"""

from manim import FadeOut

PALAVRAS_POR_SEGUNDO = 2.8  # ritmo de conversa
PAUSA = 0.2  # respiro depois de cada fala
RESPIRO = 0.3  # maior wait permitido depois que a fala já acabou


def duracao_da_fala(texto):
    return len(texto.split()) / PALAVRAS_POR_SEGUNDO + PAUSA


def _falta(cena):
    """Quanto tempo ainda falta para a última legenda terminar de ser falada."""
    inicio, texto = cena._legendas[-1]
    return inicio + duracao_da_fala(texto) - cena.time


def esperar_fala(cena):
    """Espera (wait) até a última legenda ter tido tempo de ser falada."""
    if not cena.__dict__.get('_legendas'):
        return
    falta = _falta(cena)
    if falta > 0.05:
        cena.wait(falta)


def legenda(cena, texto):
    """Começa uma legenda-guia no instante atual da cena."""
    falas = cena.__dict__.get('_legendas')
    if falas is None:
        falas = cena._legendas = []
        _preparar(cena, falas)
    esperar_fala(cena)
    falas.append((cena.time, ' '.join(texto.split())))


def _preparar(cena, falas):
    """Troca play e tear_down desta cena (só nela) por versões que cuidam das falas."""
    play = cena.play

    # Antes de tirar algo da tela, deixa a fala terminar.
    def play_esperando_a_fala(*animacoes, **kwargs):
        if any(isinstance(a, FadeOut) for a in animacoes):
            esperar_fala(cena)
        return play(*animacoes, **kwargs)

    # Só no fim se sabe quando a última fala termina. O tear_down roda depois do
    # construct e antes de o Manim gravar o .srt, então as legendas são
    # registradas ali, com início e duração já conhecidos.
    tear_down = cena.tear_down

    def registrar_legendas():
        fim = cena.time
        inicios = [t for t, _ in falas] + [fim]
        for (inicio, fala), proximo in zip(falas, inicios[1:], strict=True):
            if proximo > inicio:
                cena.add_subcaption(
                    fala, duration=proximo - inicio, offset=inicio - fim
                )
        tear_down()

    # Um wait do código dura no máximo até o fim da fala atual (ou RESPIRO, se ela
    # já acabou). Os waits com stop_condition ficam como estão.
    wait = cena.wait

    def wait_sem_tempo_morto(duration=1.0, *args, **kwargs):
        if args or kwargs.get('stop_condition'):
            return wait(duration, *args, **kwargs)
        duracao = min(duration, max(_falta(cena), RESPIRO))
        if duracao > 0.01:
            wait(duracao, **kwargs)

    cena.play = play_esperando_a_fala
    cena.wait = wait_sem_tempo_morto
    cena.tear_down = registrar_legendas

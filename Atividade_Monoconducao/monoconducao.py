class Intervalo:
    def __init__(self, inicio, fim):
        self.inicio = inicio
        self.fim = fim


def para_minutos(horario):
    horas, minutos = map(int, horario.split(":"))
    return horas * 60 + minutos


def formatar_duracao(minutos):
    horas = minutos // 60
    mins = minutos % 60
    return f"{horas:02d}h{mins:02d}min"


def calcular_monoconducao(inicio_jornada,
                          fim_jornada,
                          intervalos):

    if not intervalos:
        return fim_jornada - inicio_jornada

    intervalos.sort(key=lambda x: x.inicio)

    mesclados = []
    atual = intervalos[0]

    for proximo in intervalos[1:]:

        if proximo.inicio <= atual.fim:
            atual.fim = max(atual.fim, proximo.fim)
        else:
            mesclados.append(atual)
            atual = proximo

    mesclados.append(atual)

    tempo_compartilhado = 0

    for intervalo in mesclados:

        inicio = max(intervalo.inicio, inicio_jornada)
        fim = min(intervalo.fim, fim_jornada)

        if inicio < fim:
            tempo_compartilhado += fim - inicio

    tempo_total = fim_jornada - inicio_jornada

    return tempo_total - tempo_compartilhado


def main():

    inicio_jornada = para_minutos("09:00")
    fim_jornada = para_minutos("15:33")

    intervalos = [
        Intervalo(
            para_minutos("10:00"),
            para_minutos("10:30")
        ),

        Intervalo(
            para_minutos("10:20"),
            para_minutos("11:00")
        ),

        Intervalo(
            para_minutos("13:00"),
            para_minutos("13:30")
        )
    ]

    resultado = calcular_monoconducao(
        inicio_jornada,
        fim_jornada,
        intervalos
    )

    print("\n===== RESULTADO =====")
    print("Tempo de Monocondução:",
          formatar_duracao(resultado))


if __name__ == "__main__":
    main()
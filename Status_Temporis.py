from datetime import datetime

dia_nascimento = datetime.strptime("04/03/2001", "%d/%m/%Y")  # Data de Nascimento
dia_morte = datetime.strptime("04/03/2101", "%d/%m/%Y")  # Data de "Morte"

print("\033[2J", end="")

while True:
    segundos_ano = 365 * 24 * 60 * 60

    idade = (datetime.now() - dia_nascimento).total_seconds() / segundos_ano

    tempo_restante = dia_morte - datetime.now()
    ano_restante = tempo_restante.total_seconds() / segundos_ano

    meses_restantes = tempo_restante.total_seconds() * 12
    semanas_restantes = tempo_restante.total_seconds() / (7 * 24 * 60 * 60)
    dias_restantes = tempo_restante.total_seconds() / (24 * 60 * 60)
    horas_restantes = tempo_restante.total_seconds() / (60 * 60)
    minutos_restantes = tempo_restante.total_seconds() / 60
    segundos_restantes = tempo_restante.total_seconds()

    print("\033[H", end="")

    print("Idade:", idade)
    print("Tempo restante:", tempo_restante)
    print("Anos restante:", ano_restante)
    print("Meses:", meses_restantes)
    print("Semanas:", semanas_restantes)
    print("Dias:", dias_restantes)
    print("Horas:", horas_restantes)
    print("Minutos:", minutos_restantes)
    print("Segundos:", segundos_restantes)

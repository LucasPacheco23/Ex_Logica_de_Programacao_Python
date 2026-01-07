horaInicial = int(input("Insira hora inicial: "))
horaFinal = int(input("Insira hora final: "))

if horaInicial == horaFinal:
    duracao = 24
elif horaInicial < horaFinal:
    duracao = horaFinal - horaInicial
else:
    duracao = horaFinal + (24 - horaInicial)

print(f"O JOGO DUROU {duracao} HORA(S)")
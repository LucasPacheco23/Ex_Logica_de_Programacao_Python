duracao = int(input("Digite a duracao em segundos: "))

hora = duracao // 3600
resto = duracao % 3600
minuto = resto // 60
segundo = resto % 60

print(f"{hora}:{minuto}:{segundo}")
n = int(input("Quantas pessoas serao digitadas? "))

nome:[str] = [0 for x in range(n)]
idade:[int] = [0 for x in range(n)]
altura:[float] = [0 for x in range(n)]

for i in range(0, n):
    print(f"Dados da {i + 1}a pessoa:")
    nome[i] = str(input("Nome: "))
    idade[i] = int(input("Idade: "))
    altura[i] = float(input("Altura: "))
print()
soma = 0
for i in range(0, n):
    soma = soma + altura[i]
print(f"Altura média: {soma / n:.2f}")

cont = 0
for i in range(0, n):
    if idade[i] < 16:
        cont = cont + 1
percent = cont * 100 / n
print(f"Pessoas com menos de 16 anos: {percent:.2f}%")
for i in range(0, n):
    if idade[i] < 16:
        print(nome[i])
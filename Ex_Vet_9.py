n = int(input("Quantas pessoas voce vai digitar? "))

nome:[str] = [0 for x in range(n)]
idade:[int] = [0 for x in range(n)]

for i in range(0,n):
    print(f"Dados da {i + 1}a pessoa:")
    nome[i] = str(input("Nome: "))
    idade[i] = int(input("Idade: "))
old = 0
for i in range(0,n):
    if idade[i] > old:
        old = idade[i]

for i in range(0,n):
    if idade[i] == old:
        print(f"PESSOA MAIS VELHA: {nome[i]}")
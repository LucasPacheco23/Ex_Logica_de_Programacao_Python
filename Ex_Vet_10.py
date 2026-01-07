n = int(input("Quantos alunos serao digitados? "))

nome:[str] = [0 for x in range(n)]
n1:[float] = [0 for x in range(n)]
n2:[float] = [0 for x in range(n)]

for i in range(0,n):
    print(f"Digite nome, primeira e segunda nota do {i + 1}o aluno:")
    nome[i] = str(input("Nome: "))
    n1[i] = float(input("Nota 1: "))
    n2[i] = float(input("Nota 2: "))
print("Alunos aprovados:")
for i in range(0,n):
    media = (n1[i] + n2[i]) / 2
    if media >= 6:
        print(nome[i])
n = int(input("Quantos numeros voce vai digitar? "))

vet:[int] = [0 for x in range(n)]

for i in range(0, n):
    vet[i] = int(input("Digite um numero: "))

print()
print("NUMEROS PARES:")
quant = 0
for i in range(0, n):
    if vet[i] % 2 == 0:
        print(f"{vet[i]} ", end="")
        quant += 1
print()
print(f"QUANTIDADE DE PARES = {quant}")
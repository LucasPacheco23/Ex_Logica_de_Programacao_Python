n = int(input("Quantos numeros voce vai digitar? "))

for i in range(0, n):
    x = int(input("Digite um numero: "))
    if x == 0:
        print("Nulo")
    elif x % 2 == 0:
        if x > 0:
            print("Par positivo")
        elif x < 0:
            print("Par negativo")
    elif x % 2 != 0:
        if x > 0:
            print("Impar positivo")
        elif x < 0:
            print("Par negativo")
n = int(input("Quantos casos voce vai digitar? "))

for i in range(0, n):
    num = int(input("Entre com o numerador: "))
    denom = int(input("Entre com o denominador: "))
    if denom == 0:
        print("DIVISAO IMPOSSIVEL")
    else:
        divisao = num / denom
        print(f"Divisao = {divisao:.2f}")

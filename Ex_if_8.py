classificacao = input("Voce vai digitar a temperatura em qual escala (C/F)? ")
if classificacao == "C":
    cel = float(input("Digite o valor da celsius: "))
    fahren = (cel * 9 / 5) + 32
    print(f"Temperatura equivalente em Fahrenheit: {fahren:.2f}")
else:
    fahren = float(input("Digite o valor da fahrenheit: "))
    cel = 5/9 * (fahren - 32)
    print(f"Temperatura equivalente em celsius: {cel:.2f}")
soma = 0
quant = 0
print("Digite as idades:")
idade = int(input())

if idade < 0:
    print("IMPOSSIVEL CALCULAR")
else:
    while idade > 0:
        soma = soma + idade
        quant = quant + 1
        idade = int(input())
    media = soma / quant

    print(f"Media = {media:.2f}")
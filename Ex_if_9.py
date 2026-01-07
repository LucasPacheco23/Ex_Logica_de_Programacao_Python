cod = int(input("Codigo do produto comprado: "))
quant = int(input("Quantidade comprada: "))

if cod == 1:
    preco = 5
elif cod == 2:
    preco = 3.50
elif cod == 3:
    preco = 4.80
elif cod == 4:
    preco = 8.90
else:
    preco = 7.32

valor = preco * quant

print(f"Valor do produto: R$ {valor:.2f}")
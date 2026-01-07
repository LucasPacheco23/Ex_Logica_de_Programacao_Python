preco = float(input("Preço unitário do produto: "))
quant = int(input("Quantidade comprada: "))
dinheiro = float(input("Dinheiro recebido:: "))

troco = dinheiro - (preco * quant)

print(f"Troco = {troco:.2f}")
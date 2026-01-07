preco = float(input("Preço unitário do produto: "))
quant = int(input("Quantidade comprada: "))
dinheiro = float(input("Dinheiro recebido: "))

valor = preco * quant
troco = dinheiro - valor

if troco < 0:
    falta = valor - dinheiro
    print(f"DINHEIRO INSUFICIENTE. FALTAM {falta:.2f} REAIS")
else:
    print(f"TROCO = {troco:.2f} REAIS")
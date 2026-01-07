n = int(input("Serao digitados dados de quantos produtos? "))

nome:[str] = [0 for x in range(n)]
precoCompra:[float] = [0 for x in range(n)]
precoVenda:[float] = [0 for x in range(n)]

for i in range(0,n):
    print(f"Produto {i + 1}")
    nome[i] = str(input("Nome: "))
    precoCompra[i] = float(input("Preco de compra: "))
    precoVenda[i] = float(input("Preco de Venda: "))
percent1 = 0
percent2 = 0
percent3 = 0
for i in range(0,n):
    lucro = precoVenda[i] - precoCompra[i]
    if  lucro * 100 / precoCompra[i] < 10:
        percent1 = percent1 + 1
    elif lucro * 100 / precoCompra[i] <= 20:
        percent2 = percent2 + 1
    else:
        percent3 = percent3 + 1

print()
print("RELATORIO:")
print(f"Lucro abaixo de 10%: {percent1}")
print(f"Lucro entre 10% e 20%: {percent2}")
print(f"Lucro acima de 20%: {percent3}")

valorCompra = 0
valorVenda = 0
for i in range(0,n):
    valorCompra = valorCompra + precoCompra[i]
    valorVenda = valorVenda + precoVenda[i]
print(f"Valor total de compra: {valorCompra:.2f}")
print(f"Valor total de venda: {valorVenda:.2f}")
lucro = valorVenda - valorCompra
print(f"Lucro total: {lucro:.2f}")
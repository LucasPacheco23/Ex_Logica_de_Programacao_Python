nome = input("Nome: ")
valor = float(input("Valor por hora: "))
horas = int(input("Quantidade de horas trabalhadas: "))

pagamento = valor * horas

print(f"O pagamento para {nome} deve ser {pagamento:.2f} reais")
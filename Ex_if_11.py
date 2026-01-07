salario = float(input("Digite o salario da pessoa: "))

if salario <= 1000:
    aumento = salario * 0.20
    salarioNovo = salario + aumento
    percent = 20
elif salario <= 3000:
    aumento = salario * 0.15
    salarioNovo = salario + aumento
    percent = 15
elif salario <= 8000:
    aumento = salario * 0.10
    salarioNovo = salario + aumento
    percent = 10
else:
    aumento = salario * 0.05
    salarioNovo = salario + aumento
    percent = 5

print(f"Novo salario = R$ {salarioNovo:.2f}")
print(f"Aumento = R$ {aumento:.2f}")
print(f"Percentual = {percent:.2f} %")
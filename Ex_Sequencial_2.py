import math

base = float(input("Digite o valor da base: "))
altura = float(input("Digite o valor da altura: "))

area = base * altura
perimetro = (base + altura) * 2
diagonal = math.sqrt((base ** 2) + (altura ** 2))

print(f"Area = {area:.4f}")
print(f"Perimetro = {perimetro:.4f}")
print(f"Diagonal = {diagonal:.4f}")
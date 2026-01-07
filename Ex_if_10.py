print("Digite dois numeros inteiros:")
x = int(input())
y = int(input())

if x > y:
    troca = x
    x = y
    y = troca

if y % x == 0:
    print("Sao multiplos")
else:
    print("Nao sao multiplos")
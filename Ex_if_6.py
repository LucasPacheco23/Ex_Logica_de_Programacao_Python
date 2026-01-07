glicose = float(input("Digite o valor da glicose: "))

if glicose <= 100:
    print("Classificacao: normal")
elif glicose <= 140:
    print("Classificacao: elevado")
else:
    print("Classificacao: diabetes")
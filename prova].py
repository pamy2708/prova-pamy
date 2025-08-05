nome = input("digite seu nome")

peso = float(input("digite o seu peso"))

altura = float(input("digite a sua altura"))

imc = peso/ (altura ** altura)   

print(f" seu imc é: {.2}f")

if imc<18.5:
    print(f"{nome}tem o imc a: clasificado como esta abaixo do peso")
elif imc<18.5 or 24.9:
    print(f"{nome}tem o imc a: clasificado como peso normal")
elif imc<25.0 or 29.9:
    print(f"{nome}tem o imc a: clasificado como sobrepeso")
elif imc<30.0 or 34.9:
    print(f"{nome}tem o imc a: clasificado como obesidade grau 1")
elif imc<35.0 or 39.9:
    print(f"{nome}tem o imc a: clasificado como obesidade grau 2")
elif imc>= 40.0:
    print(f"{nome}tem o imc a: clasificado como obesidade grau 3")




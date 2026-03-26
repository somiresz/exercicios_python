#Algoritmo IMC
print("Digite sua altura (Ex: 1.60)")
altura = float(input())
print("Digite seu peso (Ex: 55.4)")
peso = float(input())
imc = peso / (altura ** 2)
print("Seu IMC é:", round(imc, 2))
# Classificação
if imc < 18.5:
    print("Abaixo do peso")
elif imc < 25:
    print("Normal")
elif imc < 30:
    print("Acima do peso")
else:
    print("Obesidade")
"""
CALCULADORA DE IMC
Calcula e classifica o Índice de Massa Corporal
"""
print("═" * 55)
print("           CALCULADORA DE IMC")
print("═" * 55)

# Solicita dados
peso = float(input("Digite seu peso (kg): "))
altura = float(input("Digite sua altura (m): "))

# Calcula IMC
imc = peso / (altura ** 2)

# Classifica IMC
if imc < 18.5:
    classificacao = "Abaixo do peso"
elif imc < 25:
    classificacao = "Peso normal"
elif imc < 30:
    classificacao = "Sobrepeso"
else:
    classificacao = "Obeso"

# Exibe resultado
print()
print("Resultado:")
print(f"Peso: {peso} kg")
print(f"Altura: {altura} m")
print(f"IMC: {imc:.2f}")
print(f"Classificação: {classificacao}")
print("═" * 55)
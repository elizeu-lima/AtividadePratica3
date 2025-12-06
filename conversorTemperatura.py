"""
CONVERSOR DE TEMPERATURA
Converte entre Celsius, Fahrenheit e Kelvin
"""
print("═" * 55)
print("           CONVERSOR DE TEMPERATURA")
print("═" * 55)

# Solicita temperatura
temperatura = float(input("Digite a temperatura: "))

# Menu de unidades
print("\nEscolha a unidade de origem:")
print("1 - Celsius (°C)")
print("2 - Fahrenheit (°F)")
print("3 - Kelvin (K)")
origem = int(input("Opção: "))

print("\nEscolha a unidade de destino:")
print("1 - Celsius (°C)")
print("2 - Fahrenheit (°F)")
print("3 - Kelvin (K)")
destino = int(input("Opção: "))

# Converte para Celsius primeiro
if origem == 1:  # Celsius
    celsius = temperatura
elif origem == 2:  # Fahrenheit
    celsius = (temperatura - 32) * 5/9
elif origem == 3:  # Kelvin
    celsius = temperatura - 273.15
else:
    celsius = temperatura

# Converte de Celsius para destino
if destino == 1:  # Para Celsius
    resultado = celsius
    unidade_destino = "°C"
elif destino == 2:  # Para Fahrenheit
    resultado = (celsius * 9/5) + 32
    unidade_destino = "°F"
elif destino == 3:  # Para Kelvin
    resultado = celsius + 273.15
    unidade_destino = "K"

# Define unidade de origem
if origem == 1:
    unidade_origem = "°C"
elif origem == 2:
    unidade_origem = "°F"
elif origem == 3:
    unidade_origem = "K"

# Exibe resultado
print()
print("Resultado:")
print(f"Temperatura original: {temperatura} {unidade_origem}")
print(f"Temperatura convertida: {resultado:.1f} {unidade_destino}")
print("═" * 55)
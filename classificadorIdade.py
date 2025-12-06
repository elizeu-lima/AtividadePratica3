"""
CLASSIFICADOR DE IDADE
Classifica a idade em categorias
"""
print("═" * 55)
print("           CLASSIFICADOR DE IDADE")
print("═" * 55)

# Solicita a idade
idade = int(input("Digite sua idade: "))

# Classifica a idade
if idade < 0:
    classificacao = "Idade inválida"
elif idade <= 12:
    classificacao = "Criança"
elif idade <= 17:
    classificacao = "Adolescente"
elif idade <= 59:
    classificacao = "Adulto"
else:
    classificacao = "Idoso"

# Exibe resultado
print()
print("Resultado:")
print(f"Idade informada: {idade} anos")
print(f"Classificação: {classificacao}")
print("═" * 55)
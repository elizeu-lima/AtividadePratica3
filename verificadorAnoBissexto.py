"""
VERIFICADOR DE ANO BISSEXTO
Verifica se um ano é bissexto
"""
print("═" * 55)
print("           VERIFICADOR DE ANO BISSEXTO")
print("═" * 55)

# Solicita o ano
ano = int(input("Digite um ano: "))

# Verifica se é bissexto
if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
    resultado = "É um ano bissexto ✓"
else:
    resultado = "NÃO é um ano bissexto ✗"

# Exibe resultado
print()
print("Resultado:")
print(f"Ano informado: {ano}")
print(f"{ano} {resultado}")
print("═" * 55)
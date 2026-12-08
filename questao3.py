print("Programa para armazenar 12 números em uma lista e mostrar a lista em ordem crescente sem mostrar o primeiro e o último valor")
print()

# Entrada de dados
numeros = []
for i in range(12):
    numero = float(input(f"Informe o {i + 1}º número: "))
    numeros.append(numero)

numeros.sort()

print()
print("Lista em ordem crescente (sem o primeiro e o último valor):")
for i in range(1, len(numeros) - 1):
    print(numeros[i], end=" ")
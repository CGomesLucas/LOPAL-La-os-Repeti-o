numeros_pares = []
numeros_impares = []

for i in range(1,11):
    numero = int(input(f"Digite o {i}º número: "))
    if numero % 2 == 0:
        numeros_pares.append(numero)
    else:
        numeros_impares.append(numero)

print(numeros_pares)
print(numeros_impares)

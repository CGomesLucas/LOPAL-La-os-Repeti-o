numeros = [47, 12, 85, 3, 61, 99, 24, 76, 38, 50]
numeros.sort()

segundo_maior = numeros.index(max(numeros)) - 1
print(numeros[segundo_maior])
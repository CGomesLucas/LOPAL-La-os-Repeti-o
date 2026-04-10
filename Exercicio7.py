frase = str(input("Digite uma frase: "))

lista_vogais = []

vogais_permitidas = "aeiouAEIOU"

for letra in frase:
    if letra in vogais_permitidas:
        lista_vogais.append(letra)

contagem = {item: lista_vogais.count(item) for item in set(lista_vogais)}
print(contagem)

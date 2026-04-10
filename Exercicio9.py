numero = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

media = sum(numero)/len(numero)

for num in numero:
    if num < media:
        print(num)

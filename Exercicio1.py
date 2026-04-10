multiplos_3 = []

for i in range(1,11):
    numero = int(input(f"Digite o {i}º numero:"))
    if numero % 3 == 0:
        multiplos_3.append(numero)

print(multiplos_3)
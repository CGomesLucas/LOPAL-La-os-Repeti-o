import math

n1 = int(input("Digite o início: "))
n2 = int(input("Digite o fim: "))

for num in range(n1, n2 + 1):
    if num > 1:

        for i in range(2, int(math.sqrt(num)) + 1):
            if num % i == 0:
                break  
        else:
            print(f"{num} é primo")
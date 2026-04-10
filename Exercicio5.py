senha_correta = "Apiatacheiadelouçaeobanheiroparecequeédebotequim"

contador = 1
while contador <= 3:
    senha_input = str(input("Digite uma senha: "))
    if senha_input == senha_correta:
        break
    contador += 1

print("Número de 3 tentativas atingido, volte mais tarde...")



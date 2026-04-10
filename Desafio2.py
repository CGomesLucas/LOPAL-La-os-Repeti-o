import random

palavras = ["perspectiva", "algoritmo", "engenharia", "programacao"]
secreta = random.choice(palavras)
tentadas = set()
erros = 0

while erros < 6:

    display = [l if l in tentadas else "_" for l in secreta]
    print(f"\nPalavra: {' '.join(display)}")
    print(f"Erros: {erros}/6 | Tentadas: {', '.join(tentadas)}")

    if "_" not in display:
        print("PARABEEEEENNNNSSS, VOCÊ GANHOOOOOUUUUU")
        break

    letra = input("Letra: ").lower()

    if letra in tentadas:
        print("Essa letra já foi utilizada")
        continue

    tentadas.add(letra)

    if letra not in secreta:
        erros += 1
        print("Erro")

if erros == 6:
    print(f"\nPerdeu! A palavra era: {secreta}")
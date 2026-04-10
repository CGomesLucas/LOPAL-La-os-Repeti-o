taxa_reproducao = float(input("Insira a taxa de reprodução (ex: 1.2 para 20%):"))
taxa_mortalidade = float(input("Insira a taxa de mortalidade (ex: 0.1 para 10%):"))
coelhos_iniciais = int(input("Insira o número de coelhos iniciais:"))
geracoes = int(input("Insira o número de gerações:"))

for g in range(geracoes):

    coelhos_iniciais = int(coelhos_iniciais * taxa_reproducao * (1 - taxa_mortalidade))
    print(f"Geração {g+1}: {coelhos_iniciais} coelhos")

print(f"População final: {coelhos_iniciais}")
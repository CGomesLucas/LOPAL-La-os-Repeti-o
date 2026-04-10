import random

caras_seguidas = 0

lista_lancamento = []

while caras_seguidas < 3:
    simular_moeda = random.choice(["cara", "coroa"])
    lista_lancamento.append(simular_moeda)
    if simular_moeda == "cara":
        caras_seguidas += 1
    else:
        caras_seguidas = 0

print(lista_lancamento)
print(f"A quantidade de tentativas necessárias para sair {caras_seguidas} caras seguidas foram {len(lista_lancamento)}")
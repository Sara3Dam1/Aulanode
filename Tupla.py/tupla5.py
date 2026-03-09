cardapio = [('coxinha', 6.0),
             ('suco', 5.5),
             ('pastel', 7.0),
             ('refrigerante', 6.5)]

print(cardapio[0])
print(cardapio[1])
print(cardapio[2])
print(cardapio[3])

#total
soma = 0

for prod, preco in cardapio:
    soma += preco

    print('Total:', soma)

    cardapio_ordenado = sorted(cardapio, key=lambda x: x[1], reverse=True)
for i, (prod, preco) in enumerate(cardapio_ordenado[:1], start=1):
        print(f'{i}º {prod} - {preco}')
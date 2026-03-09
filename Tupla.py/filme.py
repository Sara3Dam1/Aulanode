catalogo = []

catalogo_ordenado = sorted(catalogo, key=lambda x: x[2], reverse=True)

for _ in range(10):
    filme = input('Nome:').strip()
    ano = int(input('Ano: '))
    nota = float(input('Nota: ').replace(',', '.'))
    catalogo.append((filme, ano, nota))

    print('Quantidade de filmes: ', len(catalogo))

    filme_ordenado = sorted(catalogo, key=lambda x: x[2], reverse=True)
 
    print('\n===Top 3===')
    for i, (filme, ano, nota) in enumerate(catalogo_ordenado[:3], start=1):
        print(f'{i}º {filme} - {nota}')s
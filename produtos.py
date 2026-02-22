from itertools import zip_longest

def converter_preco(n):
    try: 
        return float(n)
    except ValueError:
        return 'Preço invalido'
    
produtos_nome = input('Digite os nomes dos produtos: (ex: Maçã, Pera, Banana): ')
produtos_preco = input('Digite os preços dos produtos (2.55, 1.50, 10): ')

produtos = [converter_preco(n) for n in produtos_preco.replace(',', ' ').split()]
nomes = produtos_nome.replace(',', ' ').split()

for produto, preco in zip_longest(nomes, produtos, fillvalue='Não informado'):
    print (f'{produto}: {preco}')
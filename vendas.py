def soma(lista):
    return sum(lista)

num = input('Digite os valores das venda (Ex: 150 250 350): ')
numeros = [int(n) for n in num.replace(',', ' ').split()]

valorfinal = soma(numeros)
print (f'O valor total das vendas foi: {valorfinal}')
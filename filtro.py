def pares_func(n):
    return n % 2 == 0

def impares_func(n):
    return n % 2 != 0

num = input ('Digite os números desejados(Ex: 4, 8, 12): ')
numeros = [int(n) for n in num.replace(',', ' ').split()]

pares = list(filter(pares_func, numeros))
impares = list(filter(impares_func, numeros))

print (f'Os números pares são: {pares}')
print (f'Os números impares são: {impares}')
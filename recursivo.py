def soma(n):
    if n == 1:
        print(1)
        return 1
    print(n)
    return n + soma(n-1)

numero = int(input('Digite um número: '))

valor_final = soma(numero)
print (f'O valor total da soma é: {valor_final}')
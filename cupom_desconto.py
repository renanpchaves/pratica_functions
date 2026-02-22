def calculo_porcentagem(valor, percentual):
    return valor - (valor * percentual/100)

desconto = int(input('Digite a porcentagem de desconto (Ex: 20): '))
valor_compra = float(input('Digite o valor da compra(Ex: 19.99) R$:'))

valor_final = calculo_porcentagem(valor_compra, desconto)
print(f'\nValor original: R$ {valor_compra}')
print(f'Desconto: {desconto}%')
print(f'Valor final: R$ {valor_final}')
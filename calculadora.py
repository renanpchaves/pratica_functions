#calculadora utilizando Lambda
soma = lambda x, y: x + y
subtracao = lambda x, y: x - y
multiplicacao = lambda x, y: x * y
divisao = lambda x, y: x / y if y != 0 else 'Erro: Divisao por 0!'

#funçao que define operação
def calculadora(x, operacao, y):
    if operacao == '+':
        return soma(x, y)
    elif operacao == '-':
        return subtracao(x, y)
    elif operacao == '*':
        return multiplicacao(x,y)
    elif operacao == '/':
        return divisao(x,y)
    else:
        return 'Operação inválida.'
    
#input/output
primeiro = float(input('Digite o primeiro número: '))
segundo = float(input('Digite o segundo número: '))
operacao = input('Escolha a operação (| + | - | * | / |): + ')

resultado = (calculadora(primeiro, operacao, segundo))

print(f'Resultado: {resultado}')
telefones = ["11987654321", "21912345678", "31987654321", "11911223344", "teste", "teste2"] 

#convertendo str pra int
def conversor(lista):
    nova_lista = []
    invalidos = []
    for numero in lista:
        try:
            nova_lista.append(int(numero))
        except ValueError:
            invalidos.append(numero)
    return nova_lista, invalidos

def verificar(lista):
    for numero in lista:
        if not isinstance(numero, int):
            return 'Erro na conversão dos números.'
    return 'Números convertidos.'


convertidos, invalid = conversor(telefones)
for item in invalid:
    print (f'{item} não pode ser convertido.')
for item in convertidos:
    print (f'{item} foi convertido.')
print(f'A lista de números inteiros é {convertidos}')
print (verificar(convertidos))
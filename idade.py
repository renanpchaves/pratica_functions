def calcular_idade(ano_nascimento, ano_atual):
    return ano_atual - ano_nascimento

atual = int(input('Digite o ano atual: '))
nascimento = int(input('Digite o ano de seu nascimento: '))
idade = calcular_idade(nascimento, atual)

print (f'A sua idade é: {idade}')
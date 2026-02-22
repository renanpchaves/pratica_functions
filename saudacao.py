def saudacao(horario):
    if horario < 12:
        return 'Bom dia'
    elif horario < 18:
        return 'Boa tarde'
    else:
        return 'Boa noite'

atual = int(input('Digite a hora atual (0-23): '))
print (saudacao(atual))
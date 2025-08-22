import os

while True:
    try:
        start = input('Pressione ENTER para continuar...')
        if start == '':
            ano_atual = int(input('Em que ano nós estamos? '))
            ano_nasc = int(input('Em que ano eu nasci? '))
            idade = ano_atual - ano_nasc
            print(f'Eu tenho {idade} anos!')
            break
        else:
            os.system('cls')
            continue
    except ValueError:
        print('ERRO! Digite uma resposta válida.')
        continue
    
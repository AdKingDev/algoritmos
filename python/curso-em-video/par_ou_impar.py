while True:
    num = int(input('PAR ou ÍMPAR? [0 pra sair]:   • '))

    if num == 0:
        print('Encerrando programa...')
        break
    elif num % 2 == 0:
        print('O número é PAR!')
    else:
        print('O número é ÍMPAR!')
        
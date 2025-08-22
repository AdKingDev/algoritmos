"""--> ENTER inicia
    Se start estiver fazio
        I.A. perguntará se pode andar
        se sim:
            ele vai andar
        se não:
            ele vai ficar parado
        caso contrário:
            opção inválida
    se não:
        ele vai repetir
"""

while True:
    start = input('Pressione ENTER para começar...')
    if start.strip() == '':
        cat = str(input('Posso andar? [s/n]: '))
        if cat.lower() == 's':
            print('*Andando*')
            break
        elif cat.lower() == 'n':
            print('*Ficar parado*')
        else:
            print('Opção inválida!')
    else:
        continue
    
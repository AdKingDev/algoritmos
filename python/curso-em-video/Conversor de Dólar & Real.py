import os
from time import sleep

while True:
    try:
        start = input('Pressione ENTER para iniciar...')
        if start == '':
            print('~' * 40)
            print(f'{'MENU DE OPÇÕES:':^20}')
            print(' [1] Conversor de R$ para $')
            print(' [2] Conversor de $ para R$')
            print(' [0] Sair')
            print('~' * 40, '\n')

            escolha = int(input('Escolha uma das opções: '))

            if escolha == 0:
                print('Encerrando programa...')
                sleep(1)
                break
            
            elif escolha == 1:
                os.system('cls')        
                print('=' * 40)
                print(f'{'CONVERSOR DE REAIS PARA DÓLAR':^40}')
                print('=' * 40)
                reais = float(input('R$ '))
                dolar = reais / 5.76
                print(f'$  {dolar:.2f}')

            elif escolha == 2:
                os.system('cls')
                print('-' * 40)
                print(f'{'CONVERSOR DE DÓLAR PARA REAIS':^40}')
                print('-' * 40)
                dolar = float(input('$  '))
                reais = dolar * 5.76
                print(f'R$ {reais:.2f}')

        else:
            os.system('cls')
            continue
    except ValueError:
        print('Digite uma resposta válida!')
        
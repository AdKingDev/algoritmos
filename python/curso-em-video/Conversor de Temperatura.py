import os

while True:
    try:
        print('~' * 20)
        print(f'{'Menu':^20}')
        print('[1] Fahrenheit\n[2] Celsius\n[0] Sair')
        print('~' * 20)
        
        esc = int(input('Escolha uma das opções: '))
        if esc == 0:
            print('Encerrando programa...')
            break
        elif esc == 1:
            os.system('cls')
            f = float(input('Temperatura em Fahrenheit: '))
            c = (f - 32) / 1.8
            print(f'{c:.2f} Cº') 
        elif esc == 2:
            os.system('cls')
            c = float(input('Temperatura em Celsius: '))
            f = (c * (9/5)) + 32
            print(f'{f:.2f} Fº')
        else:
            print('Opção inválida!')
            continue
    except ValueError:
        print('Erro! Digite uma opção válida.')

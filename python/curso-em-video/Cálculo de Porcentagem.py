import os

while True:
    try:
        val = float(input('Valor do Produto: '))
        por = int(input('Qual a porcentagem: '))
        fin = val * por / 100
        print(f'{por}% de {val} = {fin:.2f}')
        break

    except ValueError:
        os.system('cls')
        print('ERRO! Digite uma resposta válida.')

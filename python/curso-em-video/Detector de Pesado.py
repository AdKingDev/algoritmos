import os

os.system('cls')
kg = 0

def menu():
        print('-' * 30)
        print(f'{"DETECTOR DE PESADO":^30}')
        print(f'{f"Maior Peso até agora: {kg}kg"}')
        print('-' * 30)

while True:
        menu()
        nome = str(input('\nDigite o nome: '))
        peso = float(input(f'Digite o peso de {nome}: '))
        if nome.lower() == 'sair':
                break
        
        if peso > kg:
                kg = peso
                os.system('cls')

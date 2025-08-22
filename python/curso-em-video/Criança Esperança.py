print('-' * 40)
print(f'{"CRIANÇA ESPERANÇA":^40}')
print('-' * 40, '\n')
print('Muito obrigado por ajudar\n')
print('Menu:')
print('[1] para doar R$ 10\n[2] para doar R$ 25\n[3] para doar R$ 50\n[4] para doar outros valores\n[5] para cancelar')
valor = 0

esc = int(input('Escolha: '))
if esc == 1:
    valor = 10
elif esc == 2:
    valor = 25
elif esc == 3:
    valor = 50
elif esc == 4:
    valor += (int(input('Outro valor: ')))
elif esc == 5:
    print('Saindo...')
print(valor)

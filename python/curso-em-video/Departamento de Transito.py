print('-' * 30)
print(f'{' DEPARTAMENTO DE TRANSITO ':^30}')
print('-' * 30)

ano_atual = int(input('Ano Atual (yyyy): '))
ano_nasc = int(input('Ano de Nascimento (yyyy): '))
idade = ano_atual - ano_nasc

print(f'{'STATUS':-^30}')
print(f' IDADE: {idade} anos')
if idade >= 18:
    print(' APTO A TIRAR CARTEIRA')
else:
    print(' INAPTO PARA TIRAR CARTEIRA')
print('-' * 30)

print('-' * 30)
print(f' {"COLÉGIO MORNINGSTAR":^30} ')
print('-' * 30)
n1 = float(input('Primeira Nota: '))
n2 = float(input('Segunda Nota: '))
med = (n1 + n2) / 2
print(f'MÉDIA: {med:.1f}')
if med >= 7:
    print('ALUNO APROVADO!')
elif (med >= 5) and (med < 7):
    print('ALUNO EM RECUPERAÇÃO')
else:
    print('ALUNO REPROVADO!')

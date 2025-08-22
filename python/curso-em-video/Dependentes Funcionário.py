nome = str(input('Qual o nome do Funcionário? '))
sal = float(input('Qual o salário do Funcionário? R$ '))
dep = int(input('Qual é a quantidade de dependente: '))

if dep == 0:
    nsal = sal + (sal * 5 / 100)
elif dep in (1, 2, 3):
    nsal = sal + (sal * 10 / 100)
elif dep in (4, 5, 6):
    nsal = sal + (sal * 15 / 100)
else:
    nsal = sal + (sal*18/100)
    
print(f'O novo salário de {nome} será de R$ {nsal:.2f}')

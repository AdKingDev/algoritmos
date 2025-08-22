ano_atual = int(input('Em que ano estamos? '))
ano_nasc = int(input('Em que ano você nasceu? '))
idade = ano_atual - ano_nasc

print(f'Em {ano_atual} você terá {idade} anos.')
if idade >= 21:
    print(f'E você já terá atingido a maioridade.')
else:
    print(f'E você ainda é menor de idade.')
    
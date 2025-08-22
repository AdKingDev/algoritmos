"""
-------------------------------------------
Programa: Cálculo de Aproveitamento de um Aluno
Autor: Adriano Júnio
Descrição:
    Este programa solicita duas notas de um aluno,
    calcula a média entre elas e classifica o
    aproveitamento com base nessa média.
-------------------------------------------
"""

print('-' * 30)
print(f'{"MÉDIA DE ALUNOS":^30}')
print('-' * 30, '\n')

# Entrada das duas notas
n1 = float(input('Primeira Nota: '))
n2 = float(input('Segunda Nota: '))
print('-' * 30)

# Cálculo da média
media = (n1 + n2) / 2

# Variável para armazenar o conceito de aproveitamento
apr = ''

# Estrutura condicional para verificar o conceito
if 9 <= media <= 10:
    apr = 'A' # Excelente
elif 8 <= media < 9:
    apr = 'B' # Ótimo
elif 7 <= media < 8:
    apr = 'C' # Bom
elif 6 <= media < 7:
    apr = 'D' # Regular
elif 5 <= media < 6:
    apr = 'E' # Ruim
elif media < 5:
    apr = 'F' # Reprovado
else:
    print('Opção inválida!')

# Exibição do resultado
print(f'Média: {media}')
print(f'Aproveitamento: {apr}')

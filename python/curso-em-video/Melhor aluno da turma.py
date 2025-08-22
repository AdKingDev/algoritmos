alunos = int(input('Quantos alunos a turma tem? '))
cont = 0
maior = 0
aluno = ''

while cont < alunos:
    print(f'Aluno {cont+1}')
    nome = str(input('Nome do Aluno: '))
    nota = float(input(f'Nota de {nome}: '))
    print('_' * 30)
    if cont == 0:
        aluno = nome
        maior = nota
    else:
        if nota > maior:
            aluno = nome
            maior = nota
    cont += 1
print(f'O melhor aluno da turma é {aluno}, e sua média é de {maior:.1f}')

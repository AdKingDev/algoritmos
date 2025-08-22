print(' Contagem Inteligente ')
print('-' * 22)

inicio = int(input('Inicio: '))
fim = int(input('Fim: '))

if inicio < fim:
    while inicio <= fim:
        print(inicio, end='... ', flush=True)
        inicio += 1

elif fim < inicio:
    while inicio >= fim:
        print(inicio, end='... ', flush=True)
        inicio -= 1

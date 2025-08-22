cont = 0

try:
    num = int(input('Até que número deseja contar? '))
    salto = int(input('Contar saltando quantos números? '))
    if salto <= 0:
        salto = 1
except ValueError:
    print('Digite um número válido!')

while cont <= num:
    print(cont, end='... ', flush=True)
    cont += salto
print('Fim da contagem!')

cont = 0
s = 0

"""while cont != 5:
    num = int(input(f'Digite o {cont+1}º número: '))
    s += num
    cont += 1

print(f'A soma total dos números é {s}')"""


while True:
    num = int(input('Digite um valor: '))
    s += num
    cont += 1

    rep = str(input('Deseja continuar? [s/n]: '))
    if rep.lower() != 's':
        break
print(f'A soma total foi de {s}')

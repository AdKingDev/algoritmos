from time import sleep

cont = 10

while cont >= 0:
    print(cont, end='... ', flush=True)
    cont = cont - 1
    if cont == -1:
        print('\n')
    sleep(1)
print('Terminei de contar!')

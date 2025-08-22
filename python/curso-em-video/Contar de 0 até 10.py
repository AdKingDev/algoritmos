from time import sleep

cont = 0

while cont <= 10:
    print(cont, end='... ', flush=True)
    cont = cont + 1
    if cont == 11:
        print('\n')
    sleep(1)
print('Fim da Contagem!')

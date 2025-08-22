from time import sleep
from random import choice
import sys

carros = ['direita', 'esquerda', 'ambos', 'livre']

def espera():
     for i in range(3):
          print('.' * (i+1), end='\r', flush=False)
          sleep(0.5)
          sys.stdout.write('\033[K')


def AtravessarRua():
    print('Jarvis: - Preciso chegar ao outro lado, preciso tomar cuidado!')
    espera()

    print('=' * 80)
    while True:
            carro = choice(carros)

            if carro == 'livre':
                print('Não está vindo carro de nenhum dos lados da rua, posso atravessar com segurança!')
                espera()
                break

            elif carro == 'ambos':
                print('Está vindo carro dos dois lados, devo esperar!')
                espera()

            else:
                print(f'Está vindo carro da {carro}, devo esperar!')
                sleep(1)
                carros.remove(carro)

                print('O caminho está livre! Agora posso atravessar.')
                break         

        
    print('Consegui atravessar a rua com segurança!')
    print('=' * 80)


AtravessarRua()
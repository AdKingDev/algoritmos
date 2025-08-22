escolha = int(input('Quantas vezes você deseja converter? '))
cont = 1

while cont <= escolha:
    valor = float(input('Qual o valor em R$? '))
    dolar = valor / 6.02
    print(f'O valor convertido é US$ {dolar:.2f}')
    cont += 1

while True:
    print(f'{"Juros de 20%":-^40}\n')
    valor = int(input('Quanto deseja de emprestimo? R$ '))
    parc = int(input('Quantas parcelas? '))
    juros = valor + ((valor * 20) / 100)
    print(f'Vou pagar {parc} parcelas de R$ {juros / parc:.2f}')
    print(f'O valor total do produto com 20% de juros é de R$ {juros:.2f}\n')
    break

"""
-------------------------------------------
Programa: Analisador de Valores
Autor: Adriano Júnio
Descrição:
    Este programa calcula valores escolhidos
    pelo usuário. Ele realiza as seguintes
    operações:
    - Soma de todos os valores
    - Média dos valores
    - Contagem de valores divisíveis por 5
    - Contagem de valores nulos (iguais a 0)
    - Soma dos valores pares
-------------------------------------------
"""

# Inicializa variáveis de controle
soma = nulo = pares = divi = 0

# Laço principal para repetir a análise até o usuário decidir parar
while True:
    # Pergunta quantos valores o usuário deseja inserir
    valores = int(input('Deseja adicionar quantos valores? '))
    
    # Loop para receber os valores um por um
    for c in range(1, valores + 1):
        val = int(input(f'{c}º valor: '))  # Solicita o valor ao usuário
        
        soma += val  # Adiciona o valor à soma total

        # Verifica se o valor é divisível por 5 e positivo
        if val % 5 == 0 and val > 0:
            divi += 1
        
        # Verifica se o valor é nulo (igual a 0)
        if val == 0:
            nulo += 1

        # Verifica se o valor é par e soma aos pares
        if val % 2 == 0:
            pares += val

    # Calcula a média dos valores inseridos
    media = soma / valores

    # Exibe os resultados da análise
    print(f"""
A Soma dos valores é {soma}
A Média entre os valores é {media}
Existem {divi} números divisíveis por 5
Existem {nulo} números nulos
A soma dos pares é {pares}
""")

    # Pergunta ao usuário se deseja continuar
    continuar = input('Deseja continuar? [S/N] ').strip().upper()
    if continuar != 'S':
        break  # Encerra o loop se o usuário não quiser continuar

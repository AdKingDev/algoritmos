"""==> Sequência de Fibonacci   
        1. Cria uma lista vazia para armazenar os números sequência
        2. Define os dois primeiros números da sequência
        3. Repete o bloco 'n' vezes
        4. Adiciona o número atual (a) na lista
        5. Atualiza os valores de 'a' e 'b'
        6. Retorna a lista com os números gerados
        7. O usuário escolhe até onde o código irá
        8. Mostra a sequência de fibonacci até o final escolhido"""

def fibonacci(n):
    sequencia = [] #1
    a, b = 0, 1 #2

    for _ in range(n): #3
        sequencia.append(a) #4
        a, b = b, a + b #5
    return sequencia #6

fim = int(input('A sequência se repetirá quantas vezes? ')) #7
print(fibonacci(fim)) #8

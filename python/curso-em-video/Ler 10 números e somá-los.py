soma = 0
maior = menor = None

for n in range (1, 11):
    num = int(input(f'{n}º Número a ser somado: '))

    if n == 1:
        maior = menor = num
    else:
        if num > maior:
            maior = num
        if num < menor:
            menor = num
    soma += num

print(f'A soma de todos os números é de {soma}\nO maior número digitado foi {maior}, enquanto o menor número digitado foi {menor}')

"""Somar os números impares"""
impar = 0

for c in range(10):
    num = int(input('Digite um número: '))
    if num % 2 == 1:
        impar += num

print(f'A soma dos números ímpares é {impar}')

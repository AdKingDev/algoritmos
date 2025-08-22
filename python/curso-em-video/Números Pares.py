par = []

for c in range(5):
    num = int(input('Digite um número: '))
    if num % 2 == 0:
        par.append(num)

print(f'Os números pares foram {par}')

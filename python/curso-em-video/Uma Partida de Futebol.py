print('-' * 30)
print(f"{'BANGU X MADUREIRA':^30}")
print('-' * 30, '\n')

ban = int(input('Quantos gols do BANGU? '))
mad = int(input('Quantos gols do MADUREIRA? '))
print('-' * 30)

if ban > mad:
    dif = ban - mad
else:
    dif = mad - ban

if dif == 0:
    status = 'Empate'
elif 0 <= dif <= 3:
    status = 'Normal'
else:
    status = 'Goleada'

print(f'DIFERENÇA: {dif}')
print(f'STATUS: {status}')
print('-' * 30)

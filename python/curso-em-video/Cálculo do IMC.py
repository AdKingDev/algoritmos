while True:
    print(f'{' CÁLCULO DO IMC ':=^30}')

    m = float(input('Massa (Kg): '))
    a = float(input('Altura (m): '))
    imc = m / (a ** 2)
    print(f'IMC: {imc:.2f}')
    
    if imc < 17:
        print('Você está muito abaixo do peso!')
    elif imc >= 17 and imc <= 18.5:
        print('Você está abaixo do peso!')
    elif imc >= 18.5 and imc <= 25:
        print('Parabéns, você está no seu peso ideal!')
    elif imc >= 25 and imc <= 30:
        print('Você está com sobrepeso!')
    elif imc >= 30 and imc <= 35:
        print('Cuidado, você está com Obesidade!')
    elif imc >= 35 and imc <= 40:
        print('Você está com obesidade severa!')
    else:
        print('Cuidado! Você está com obesidade mórbida.')
        
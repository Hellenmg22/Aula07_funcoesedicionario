def saudacao():
    print('\nOlá, como vai?')
    print('Você está bem?')


def saudacao2(nome):
    print(f'\nOlá {nome}, como vai?')
    print(f'Você está bem, {nome}?')


def soma(a, b):
    print(f'Valor de a é {a}')
    print(f'Valor de b é {b}')
    r = a + b
    return r

# nome = input('Informe sua graça:')
# saudacao2(nome)
# saudacao2('Maria')
# saudacao2('Pedro')
# ---------------------------------------------


total = soma(5, 9)
#print(total)
# ---------------------------------------------

for i in range(3):
    num1 = int(input('\nDigite um número:'))
    num2 = int(input('Digite outro número:'))
    resposta = soma(num1, num2)
    print(f'Resultado {resposta}')
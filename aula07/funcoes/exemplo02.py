def dobro(n):
    d = n * 2
    return d

def triplo(n):
    t = n * 3
    return t

def quadrado(n):
    q = n **2
    return q

num = int(input('\nDigite um número:'))

resultado_dobro = dobro(num)
print(f'Dobro: {resultado_dobro}')

resultado_triplo = triplo(num)
print(f'Triplo: {resultado_triplo}')

resultado_quadrado = quadrado(num)
print(f'Quadrado: {resultado_quadrado}')
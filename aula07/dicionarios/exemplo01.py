produto1 = {}
print(produto1)


produto = {
    'nome': 'Notebook',
    'preço': 3500,
    'marca': 'Lenovo'
    # 'preço': 2000  # não pode repetir a chave
}

print(produto)

print(produto['preço'])

produto['nome'] = 'Notebook HP'

produto['tela'] = '17"'

del produto['marca']

print(produto)
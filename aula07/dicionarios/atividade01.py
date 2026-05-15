contatos = []

for i in range(5):
    print(f'\nCadastro do contato {i+1}')
    contato = {}

    contato['nome'] = input('Digite o nome completo:')
    contato ['telefone'] = input('Digite o telefone móvel:')
    contato ['e-mail'] = input('Digite o endereço de e-mail:')
    contatos.append(contato)

# print(contatos)
# i = 0
# print('\nLista de Contatos')
# for c in contatos:
#     print(f'Contato {i+1}')
#     print(c)
#     i += 1

i = 0
print('\nLista de Contatos')
for i, c in enumerate(contatos):
    print(f'Contato {i+1}')
    print(c)
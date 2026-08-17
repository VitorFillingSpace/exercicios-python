vendas = [1200 , 1500 , 300 , 800 , 900 , 100 , 450]
dias = ['Segunda' , 'Terça' , 'Quarta' , 'Quinta' , 'Sexta' , 'Sábado' , 'Domingo']

# Ordenar uma lista

vendas.sort()
print(vendas)

# Colocando lista em ordem crescente
vendas_crescente = sorted(vendas)
print(vendas_crescente)

# Colocando lista em ordem decrescente
vendas_decrescente = sorted(vendas, reverse=True)
print(vendas_decrescente)

# Contar os dias de vendas
dias_venda = len(dias)
print(f'Os dias de venda foram {dias_venda}')

# Somando valores
valor_total = sum(vendas)
print(f'O valor total de todas as vendas é {valor_total}')

valor_max = max(vendas)
valor_min = min(vendas)

print(f'A maior venda foi {valor_max} e a menor venda foi {valor_min}')

for i, venda in enumerate(vendas):
    print(f'Venda número {i} : {venda}')

for dia, venda in zip(dias , vendas):
    print(f'{dia} : {venda}')


# lista1 = [100, 200 , 300 , 400 , 580]
# lista2 = [1 , 3 , 8 , 4 , 5]
# lista3 = ['a', 'b' , 'c' , 'd' , 'e']
# lista4 = ['Mirelly' , 'Matheus' , 'Lucas' , 'Nathan' , 'Vitor']

# for numero, n, letra, nome in zip(lista1,lista2,lista3,lista4):
#     print(f'{numero} , {n} , {letra} , {nome}')


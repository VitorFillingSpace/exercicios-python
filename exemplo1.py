produtos = ['TV' , 'Celular' , 'Tablet' , 'Notebook' , 'Mouse' , 'Teclado']
precos = [2500 , 1800, 1500 , 3000 , 50 , 100]

# Testando FOR EACH em uma lista de cálculo de imposto

for preco in precos:
    print(f'{preco * 1.1:.2f}')

# Testando FOR in range (percorrendo uma lista com um índice)

for i in range(len(precos)):
    produto = produtos[i]
    preco = precos[i]
    print(produto,preco)


# Testando o enumerate

for i, preco in enumerate(precos):
    produto = produtos[i]
    print(produto,preco)
# Criando a própria função

def cadastrar_produtos():
    produto = str(input('Insira o nome do produto a ser cadastrado: '))
    produto = produto.lower()
    print(f'O produto {produto} foi cadastrado com sucesso.')

cadastrar_produtos()
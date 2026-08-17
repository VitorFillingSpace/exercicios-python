'''funcionarios = [
    "Ana Silva",
    "Bruno Souza",
    "Carla Oliveira",
    "Daniel Santos",
    "Eduardo Lima",
    "Fernanda Costa",
    "Gabriel Alves",
    "Helena Rocha",
    "Igor Martins",
    "Juliana Ribeiro",
    "Kleber Dias",
    "Larissa Mendes",
    "Marcos Vinicius",
    "Natália Pires",
    "Otávio Farias",
    "Patrícia Ramos",
    "Quintino Azevedo",
    "Renata Castro",
    "Samuel Moreira",
    "Tatiane Cardoso",
    "Ubiratan Nunes",
    "Vanessa Guimarães",
    "Wagner Freitas",
    "Ximena Duarte",
    "Yuri Bernardes",
    "Zuleica Viana",
    "Alexandre Pinto",
    "Bianca Correia",
    "Caio Mesquita",
    "Débora Siqueira"
]
for funcionario in funcionarios:
    print(funcionario)

for i, funcionario in enumerate(funcionarios):
    print(f'O nome do funcioário {i} é {funcionario}')'''



# Usando exemplo de produtos em estoque

produtos =  ['Coca' , 'Pepsi' , 'Guaraná' , 'Sprite' , 'Fanta' , 'Dolly' , 'Tubaína' , 'Convenção' , 'Guaraná Jesus']
estoque = [330 , 164 , 354 , 943 , 666 , 314 , 201 , 684 , 734]
estoque_minimo = 350

for i, quantidade in enumerate(estoque):
    if quantidade < estoque_minimo:
        print(f'O produto {produtos[i]} está abaixo do estoque mínimo. Temos apenas {quantidade} unidades disponíveis.')
vendas = [
    ['João' , 15000],
    ['Maria' , 5000],
    ['Jorge' , 8000],
    ['Marcos' , 2500],
    ['Leonardo' , 9000],
    ['Felipe' , 12000]
]

meta_vendas = 10000

for item in vendas:
    if item[1] >= meta_vendas:
        print(f'Vendedor {item[0]} bateu a meta com {item[1]} em vendas!!')
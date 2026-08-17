import statistics

vendas = [150 , 90 , 2000 , 30 , 120 , 3 , 4 , 4 , 4 , 2 , 2 , 2 , 2 , 2 , 2 ]

media_vendas = (sum(vendas)/len(vendas))

print(media_vendas)

media = statistics.mean(vendas)
print(media)

mediana = statistics.median(vendas)
print(mediana)

moda = statistics.mode(vendas)
print(moda)
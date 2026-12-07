
valores = input().split()

# Converter os valores para float
precos = [float(valor) for valor in valores]

# Seleccionar apenas os preços acima de 10
caros = [preco for preco in precos if preco > 10]

# Aplicar desconto de 10% e arredondar para 2 casas decimais
com_desconto = [round(preco * 0.90, 2) for preco in precos]

print("Preços:", precos)
print("Preços caros:", caros)
print("Preços com desconto:", com_desconto)

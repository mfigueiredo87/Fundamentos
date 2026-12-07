
produto = input()
valor = float(input())

if valor >= 200:
    desconto = 20
elif valor >= 100:
    desconto = 10
else:
    desconto = 0

valor_desconto = valor * desconto / 100
valor_final = valor - valor_desconto

print(f"Produto: {produto}")
print(f"Desconto: {desconto}%")
print(f"Valor final: {valor_final:.2f}")

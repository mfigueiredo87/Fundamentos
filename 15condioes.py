#informaoes sobre o filme
"""nome = input("Digite o nome do filme: \n")
ano = int(input("Digite o ano do filme: \n"))
nota = float(input("Digite a nota de avaliacao do filme: \n"))

#verificar se o filme e bom ou ruim
if nota > 8.0 and ano > 2015:
    print(f"O filme {nome} é bom e recente.")
else:
    print(f"O filme {nome} não atingiu uma boa nota.")
"""

#usando elif
num1 = float(input("Digite o primeiro numero: \n"))
num2 = float(input("Digite o segundo numero: \n"))

operacao = input("Digite a operacao a ser realizada: (+ - * /)\n")

if operacao == "+":
    result = num1 + num2
elif operacao == "-":
    result = num1 - num2
elif operacao == "*":
    result = num1 * num2
elif operacao == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        print("Nao pode calcular a divisao")
        result = 0
else:
    print("Operacao invalida. Tente novamente")
    result = 0

print(f"Resultado da operacao: {result:.2f}")
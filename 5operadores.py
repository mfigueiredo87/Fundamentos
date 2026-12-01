#aula sobre operadores
num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))

#aritmeticos
soma = num1 + num2
subtracao = num1 - num2
multiplicacao = num1 * num2
divisao = num1 / num2
modulo = num1 % num2 #resto da divisao
exponenciacao = num1 ** num2 #num1 elevado a num2

print("Operadores Aritméticos")
print("Soma: ", soma)
print("Subtração: ", subtracao)
print("Multiplicação: ", multiplicacao)
print("Divisão: ", divisao)
print(f"Resto da divisao de {num1} por {num2} =  {modulo}")
print(f"Potencia do numero {num1} por {num2} = {exponenciacao}")

#comparacao
print("Operadores de Comparação")
igual = num1 == num2
diferente = num1 != num2
maior = num1 > num2
menor = num1 < num2
maior_igual = num1 >= num2
menor_igual = num1 <= num2

print(f"O número {num1} é igual ao número {num2}? {igual}")
print(f"O número {num1} é diferente do número {num2}? {diferente}")
print(f"O número {num1} é maior que o número {num2}? {maior}")
print(f"O número {num1} é menor que o número {num2}? {menor}")
print(f"O número {num1} é maior ou igual ao número {num2}? {maior_igual}")
print(f"O número {num1} é menor ou igual ao número {num2}? {menor_igual}")

#operadores de atribuicao
print("Operadores de Atribuição")
num1 += num2  # equivalente a num1 = num1 + num2
print(f"O número {num1} é igual ao número {num2}? {igual}")
num1 -= num2  # equivalente a num1 = num1 - num2
print(f"O número {num1} é igual ao número {num2}? {igual}")
num1 *= num2  # equivalente a num1 = num1 * num2
print(f"O número {num1} é igual ao número {num2}? {igual}")
num1 /= num2  # equivalente a num1 = num1 / num2
print(f"O número {num1} é igual ao número {num2}? {igual}")
num1 %= num2  # equivalente a num1 = num1 % num2
print(f"O número {num1} é igual ao número {num2}? {igual}")
num1 **= num2  # equivalente a num1 = num1 ** num2
print(f"O número {num1} é igual ao número {num2}? {igual}")
num1 //= num2  # equivalente a num1 = num1 // num2
print(f"O número {num1} é igual ao número {num2}? {igual}")

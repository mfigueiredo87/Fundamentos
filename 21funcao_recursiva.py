#criando fatorial de um numero
"""
fatorial de um numero:
1 -> 1*1
2 -> 2*1
3 -> 3*2*1
"""
#calculando factorial
def factorial(num):
    if num == 1:
        return 1
    else:
        return (num * factorial(num - 1))
number = int(input("Digite o numero para o factorial: \n"))
print(f"O factorial de {number} é {factorial(number)}")

#soma total de um numero
def total_sum(num):
    if num == 1:
        return 1
    else:
        return(num + total_sum(num - 1))
    
num = int(input("Digite o numero para calcular: \n"))
print(f"A soma todal de {num} é {total_sum(num)}")

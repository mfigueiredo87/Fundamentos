"""

Exercício 11 - Loop For
Escreva um programa que:

Leia um número inteiro N, que representa a quantidade de produtos da compra.

Use um laço for para ler, N vezes, o nome e o preço (float) de cada produto.

Imprima cada produto numerado, no formato:
1. Nome - R$ 0.00

Ao final, imprima o total da compra com duas casas decimais.

Exemplo

Entrada:

3
Arroz
15.50
Feijão
8.90
Macarrão
6.75
Saída:

1. Arroz - R$ 15.50
2. Feijão - R$ 8.90
3. Macarrão - R$ 6.75
Total: R$ 31.15
"""
n = int(input())

total = 0

for i in range(n):
    nome = input()
    preco = float(input())

    print(f"{i + 1}. {nome} - AO$ {preco:.2f}")

    total += preco

print(f"Total: AO$ {total:.2f}")

#estrutura - lista
# a lista serve para armazenar varios valores em uma unica variavel
filmeMatrix = ["Matrix", "1999", "8.7", "True"]

print(filmeMatrix)

print(50*"-")
#lista de filmes
filmeLista = [
    "Matrix", "Lagrimas do Sol",
    "8.A Luta do Poder", "Combate Mortal",
    "Velocidade Furiosa 8"]
#buscar os dois primeiros itens da lista
print("Dois primeiros itens da lista: \n", filmeLista[:2])

#buscar o ultimo item 
print("Último item da lista: \n", filmeLista[-1])

#buscar o penultimo item
print("Penúltimo filme da lista: \n", filmeLista[-2])

#buscar filme ate uma determinada posição
print("Filmes até a terceira posição: \n", filmeLista[:3])

#busar filme de uma posicao em diante
print("Filmes a partir da segunda posição: \n", filmeLista[1:])
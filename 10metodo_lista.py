filmeLista = [
    "Matrix", "Lagrimas do Sol",
    "8.A Luta do Poder", "Combate Mortal",
    "Velocidade Furiosa 8"]

#tamanho da lista
print("Tamanho da lista: \n", len(filmeLista))

#recuperar um item da lista pelo nome
print(filmeLista.index("Matrix"))

#recuperar um item da lista pelo indice
print(filmeLista[0])

#adicionar item ao final da lista
filmeLista.append("O Poderoso Chefão")
print(filmeLista)

# ordenar a lista
filmeLista.sort()
print(filmeLista)

#copiar os itens de uma lista para a outra
filmesCopy = filmeLista.copy()
#remover um item na lista
filmesCopy.remove("Matrix")
print(filmesCopy)



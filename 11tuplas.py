filmeTupla = (
    "Matrix", "Lagrimas do Sol",
    "8.A Luta do Poder", "Combate Mortal",
    "Velocidade Furiosa 8")

print(filmeTupla)

#tamanho da tupla
print("Tamanho da tupla: \n", len(filmeTupla))

#recuperar um item da tupla pelo nome
print(filmeTupla.index("Matrix"))

#buscar os dois primeiros itens da tupla
print("Dois primeiros itens da tupla: \n", filmeTupla[:2])

#buscar o ultimo item
print("Último item da tupla: \n", filmeTupla[-1])

#buscar filme ate uma determinada posição
print("Filmes até a terceira posição: \n", filmeTupla[:3])

#buscar filme de uma posicao em diante
print("Filmes a partir da segunda posição: \n", filmeTupla[1:3])

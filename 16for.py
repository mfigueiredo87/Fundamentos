#lacos de repeticao for
#lista de filmes
moviesList = ["Titanic","Velocidade Furiosa 8", "Hacker", "A ultima Batalha"]

#iterando valores de uma lista (acessar os valores da lista)
for movie in moviesList:
    print(movie)

#usando break quando a condicao for atendida
for movie in moviesList:
    if movie == "Hacker":
        break
    print(movie)  

#quando a condicao for atendida, o loop vai para a proxima iteraca
for movie in moviesList:
    if movie == "Hacker":
        continue
    print(movie)

# utilizando a avaliacao do filme
movieName = input("Digite o nome do Filme.\n")
movieRating = int(input("Digite quantas avaliacoes deseja fazer:\n"))

total = 0
for i in range(movieRating):
    nota = float(input("Digite a nota do filme"))
    total += nota

if movieRating > 0:
    average = total / movieRating
else:
    average = 0

print(f"A media de avaliacao do filme {movieName} eh: {average:.2f}")

#print(moviesList)
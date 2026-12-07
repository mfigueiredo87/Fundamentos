# listando valores de 0 a 10 menores do do que 4
listNumbers = [i for i in range(10) if i <4] 
print(listNumbers)

#lista de filmes
moviesList = ["Titanic","Velocidade Furiosa 8", "Hacker", "A ultima Batalha"]

# filmes que possuem a letra 'e' no titulo 
moviesWithE = [movie for movie in moviesList if 'e' in movie.lower()]
print(moviesWithE)

# mapear os filmes assistidos 
moviesWatched = [movie for movie in moviesList if movie != "Hacker"]
print(moviesWatched)

#encontrando um filme pelo nome 
while True:
    searchName = input("Digite o nome do filme para buscar na lista (ou sair para encerrar): \n")
    if searchName.lower()== "sair":
        print("Programa encerrado")
        break
    foundMovies = [movie for movie in moviesList if searchName.lower() in movie.lower()]
    if foundMovies:
        print(f"Filme(s) encontrado (s) com o nome: {searchName}:")
        for foundMovie in foundMovies:
            print(foundMovie)
    else:
        print(f"Nenhum filme foi encontrado com o nome {searchName}. Tente novamente!")

    
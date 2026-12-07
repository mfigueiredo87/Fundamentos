#lista de filmes
moviesList = ["Titanic","Velocidade Furiosa 8", "Hacker", "A ultima Batalha"]

# iterando valores de uma lista de filmes
index = 0
while index < len(moviesList):
    print(moviesList[index])
    index += 1
    
# quando a condicao for atendida, o loop sera encerrado
index = 0
while index < len(moviesList):
    if moviesList[index] == "Hacker":
        break
    print(moviesList[index])
    index += 1

# quando a condicao for atendida, o loop vai para a proxima iteracoa
index = 0
while index < len(moviesList):
    if moviesList[index] == "Hacker":
        index += 1
        continue
    print(moviesList[index])
    index += 1

# avaliacao de filme usando while
movieName = input("Digite o nome do Filme.\n")
movieRating = int(input("Digite quantas avaliacoes deseja fazer:\n"))

total = 0
count = 0

while count < movieRating:
    note = float(input("Digite a nota para o filme: \n"))
    total += note
    Tcount += 1

if movieRating > 0:
    average = total / movieRating
else:
    average = 0

print(f"A media de avaliacao do filme {movieName} eh: {average:.2f}")


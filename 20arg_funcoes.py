#funcoes com parametros
#funcao que imprime um nome completo
def full_name(first_name, last_name):
    print(f"Nome é: {first_name} {last_name}")

full_name("Manuel","Figueiredo")

#funcao para somar dois numeros 
def sum_number(a,b):
    return a + b

print(f"A soma é: {sum_number(10,30)}")
#funcao com parametro default
def address(country="Angola"):
    print(f"Eu moro em: {country}")

address()
#se mudar de pais
address("Portugal")

#funcao para avaliar um filme
def rate_movie(num_ratings, movie_name):
    total = 0
    for i in range(num_ratings):
        note = float(input("Digite a nota para o filme: \n"))
        total += note
    
    if num_ratings > 0:
        average = total / num_ratings
    else:
        average = 0
        
    print(f"Media de avaliacao do filme: {movie_name} é: {average:.2f}")
    
rate_movie(2, "Sonic")

# funcao de potencia de um numero com lambda
power = lambda num: num **2
print(power(5))
print(power(9))

#funcao que verifica se o numero é par
is_even = lambda x: x % 2 == 0
print(is_even(27))
print(is_even(30))

# funcao que divide um numero por outro
div_num = lambda x, y: x / y
print(div_num(10, 2))
print(div_num(6, 3))

# funcao que inverte uma string
reverse_string = lambda e: e[::-1]
print(reverse_string("Vencedor a cada dia."))

#funcionalidade relacionada aos filmes
movie_list = ["Titanic", "A Ultima Batalha", "Eventos Finais", "Hacker"]
ratings = {
    "Titanic":[8.5,9.0,7.5],
    "A Ultima Batalha":[5.5,6.0,7.5],
    "Eventos Finais":[6.5,9.0,7.2],
    "Hacker":[8.5,9.0,4.5],
}

#funcao para calcular a media de avaliacoes de um filme
average_rating = lambda movie_name: sum(ratings[movie_name]) / len(ratings[movie_name])
print(f"Media de avaliacao do filme Titanic: {average_rating("Titanic")}")

#verificar se um filme esta na lista
check_movie = lambda movie_name: movie_name in movie_list 
print(f"Titanic esta na lista? {check_movie("Titanic")}")  

# funcao para recomendar um filme com base na avaliacao media
recommend_movie = lambda movie_name: f"Recomendo assistir {movie_name} com media de {average_rating(movie_name):.2f}"        
print(f"{recommend_movie("Hacker")}")



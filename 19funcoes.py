# funcao para imprimir uma mensagem
def welcome():
    print("Bem vindo ao Sistema de Filmes")
    
#executar a funcao
welcome()

#funcao para calcular a media de notas
def calculate_avarage():
    num_ratings = int(input("Digite qantas avaliacoes deseja fazer pro filme: \n"))
    total = 0
    for i in range(num_ratings):
        note = float(input("Digite a nota para o filme: \n"))
        total += note
    
    if num_ratings > 0:
        average = total / num_ratings
    else:
        average = 0
    
    return average
print(f"A media de avaliacoes é: {calculate_avarage():.2f}")

# funcao para cadastrar um filme
def create_movie():
    nome = input("Digite o nome do filme: \n")
    ano_lancamento = int(input("Digite o ano de lançamento do filme: \n"))
    precoFilme = float(input("Digite o preco do filme: \n"))
    notaFilme = float(input("Digite a nota do filme: \n"))
    
    print(f"{nome} ({ano_lancamento}) - AO {precoFilme}")

create_movie()
create_movie()

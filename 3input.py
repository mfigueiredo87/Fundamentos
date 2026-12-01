#trabalhando com inputs

nome = input("Digite o nome do filme: \n")
ano_lancamento = int(input("Digite o ano de lançamento do filme: \n"))
notaFilme = float(input("Digite a nota do filme: \n"))
planoIncluso = input("O filme está incluso no plano? (Sim/Não) \n")

print("Imprimindo os dados do filme")
print("O nome do filme é:", nome)
print("O ano de lançamento do filme é:", ano_lancamento)
print("A nota do filme é:", notaFilme)
print("O filme está incluso no plano?", planoIncluso)

print("Fim do programa")
print("Mostre os tipos de dados das variáveis")
print("O nome do filme é:", type(nome))
print("O ano de lançamento do filme é:", type(ano_lancamento))
print("A nota do filme é:", type(notaFilme))
print("O filme está incluso no plano?", type(planoIncluso))
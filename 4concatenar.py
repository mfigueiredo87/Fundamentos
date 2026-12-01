#concatenar

nome = input("Digite o nome do filme: \n")
ano_lancamento = int(input("Digite o ano de lançamento do filme: \n"))
notaFilme = float(input("Digite a nota do filme: \n"))
planoIncluso = input("O filme está incluso no plano? (Sim/Não) \n")

#primeira alternativa usando o sinal de ,
print("Titulo do filme:", nome)
print("Ano de lançamento:", ano_lancamento)
print("Nota do filme:", notaFilme)
print("Está incluso no plano?", planoIncluso)

#alternativa 2 usando vírgula
print("O filme", nome, "foi lançado em", ano_lancamento, "e recebeu a nota", notaFilme, ". Está incluso no plano?", planoIncluso)

#alternativa 3 - uando fstrings
print(f"O filme {nome} \n"
      f"foi lançado em {ano_lancamento} \n"
      f"e recebeu a nota de: {notaFilme} \n"
      f"Está incluso no plano? {planoIncluso}")

#alternativa 4 - usando format
print("O filme {} foi lançado em {} e recebeu a nota {}. Está incluso no plano? {}".format(nome, ano_lancamento, notaFilme, planoIncluso))

#alternativa 5 - usando concatenar
print("O filme " + nome + " foi lançado em " + str(ano_lancamento) + " e recebeu a nota " + str(notaFilme) + ". Está incluso no plano? " + planoIncluso)
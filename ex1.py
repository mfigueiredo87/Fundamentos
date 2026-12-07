#primeira pergunta
#primeiroNome = input("Digite seu primeiro nome: ")
#segundoNome = input("Digite seu sobrenome: ")

#nomeCompleto = f"{segundoNome} {primeiroNome}"

#print(nomeCompleto)

#segunda pergunta
texto = "Eu gosto muito de Python"
palavras = texto.split()
textoInvertido = " ".join(palavras[::-1])
print(textoInvertido)

#exercicio do palindromo
texto1 = input("Digite um texto: ")
texto2 = input("Digite outro texto: ")

#remove espaco e deixa nome em minusculo
texto1_format = texto1.lower().replace(" ", "")
texto2_format = texto2.lower().replace(" ", "")

#verificar se o texto original é igual ao texto invertido
#palindromo1 = texto1_format == texto1[::-1]
#palindromo2 = texto2_format == texto2[::-1]

#print(palindromo1)
#print(palindromo2)

#outa forma de verificar se é palindromo
if texto1_format == texto1_format[::-1]:
    print(f"{texto1} é um palíndromo")
else:
    print(f"{texto1} não é um palíndromo")



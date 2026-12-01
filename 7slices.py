nomeFilme = "Lagrimas do Sol da vida"

#string[inicio:fim] - indice comeca na posicao 0 | indice final na posicao -1
print(nomeFilme)
print(nomeFilme[0:5])  # L
print(nomeFilme[0:8])  # Lagrimas
print(nomeFilme[9:12])  # do
print(nomeFilme[13:16])  # Sol

#pegar a ultima posicao da string
print(nomeFilme[-1])  # l
print(nomeFilme[:18])  # d

#buscar toda a string da 3 ate a ultima posicao
print(nomeFilme[3:])  # rimas do Sol da vida

#buscar string de 2 em 2
print(nomeFilme[::2])  # Lgias o a a

#buscar string de 3 em 3
print(nomeFilme[::3])  # Lr o a i

print(nomeFilme[1::2]) #buscar string de 2 em 2 a partir da posicao 1
#inverter uma string de traz para frente
print(nomeFilme[::-1])  # adiv alS od samirgaL

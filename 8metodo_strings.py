nomeFilme = "Nenhum Sistema está livre de erros."
filmeDescricao = """
        Nenhum sistema está livre de erros.
        Nenhum sistema é perfeito, e todos os sistemas,  
        estão sujeitos a falhas.
    """
    
    #converter para maiusculo
print(nomeFilme.upper())  # NENHUM SISTEMA ESTÁ LIVRE DE ERROS.
#converter para minusculo
print(nomeFilme.lower())  # nenhum sistema está livre de erros.

#deixar a primeira letra maisucla
print(nomeFilme.capitalize())  # Nenhum sistema está livre de erros.
print(nomeFilme.title())  # Nenhum Sistema Está Livre De Erros.

#retornar a string centralizada com caracter de preenchimento
print(nomeFilme.center(50, "-"))  # ---------Nenhum Sistema está livre de erros.---------

#trazer a posicao de um caracter da string
print(nomeFilme.find("l"))  # 24, returns the index of the first occurrence of "livre"
#quantas letras "e" existem na string
print(nomeFilme.count("e"))  # 4, counts the occurrences of "e" in the string

#substituir uma palavra por outra
print(nomeFilme.replace("Sistema", "Governo"))  # Nenhum Sistema está livre de problemas.

#quebrar uma string em partes
print(filmeDescricao.split(","))  # ['Nenhum', 'Sistema', 'está', 'livre', 'de', 'erros.'], splits the string into a list of words

nome = "Manuel"
sobrenome= "Silva"
nome = nome.upper()  # manuel
print(f"{nome} {sobrenome}")  # Manuel Silva, using f-string for formatting
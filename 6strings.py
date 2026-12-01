movieNome = "Inception"
movieNome2 = "inception"

print(movieNome == movieNome2)  # False, because of case sensitivity
print(movieNome.lower() == movieNome2.lower())  # True, both are converted to lowecase

#string multinivel
movieDescricao = """
        Inception is a 2010 science fiction 
        action film written and directed by 
        Christopher Nolan, who also produced the 
        film with Emma Thomas, his wife. The film
        stars Leonardo DiCaprio as a professional 
        thief who steals information by infiltrating 
        the subconscious of his targets. 
        He is offered a chance to have his criminal 
        history erased as payment for the implantation 
        of another person's idea into a target's subconscious. 
"""
print(movieDescricao)

#multiplicacao de strings
linha = "="
print(linha * 50)

#procurar uma palavra dentro de um texto
print("person" in movieDescricao)  # True, because the word "within" is present in the description


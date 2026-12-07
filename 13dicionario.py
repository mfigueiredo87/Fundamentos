
#criar um dicionario 
filmeInception = {
    "titulo": "Inception",
    "ano": 2010,
    "diretor": "Christopher Nolan",
    "avaliacao": 8.8,
    "generos": ["Ação", "Ficção Científica", "Suspense"]
}

print("Dicionário do filme: \n", filmeInception)

print(len(filmeInception))

#recuperar elemento do dicionario
print("Título do filme: \n", filmeInception["titulo"])

#usando o metodo get
print("Ano do filme: \n", filmeInception.get("ano"))
#buscar apenas a chave do dicionario
print("Chaves do dicionário: \n", filmeInception.keys())

#pegar apenas os valores do dicionario
print("Valores do dicionário: \n", filmeInception.values())
#buscar os itens do dicionario com chave e valor
print("Itens do dicionário: \n", filmeInception.items())

#adicionar itens no dicionario
filmeInception["elenco"] = ["Leonardo DiCaprio", "Joseph Gordon-Levitt", "Elliot Page"]
print("Dicionário atualizado: \n", filmeInception)

#actualizar itens do dicionario
filmeInception.update({"avaliacao": 9.0})
print("Dicionário atualizado: \n", filmeInception)

#remover o item no dicionario
filmeInception.pop("elenco")
print("Dicionário atualizado: \n", filmeInception)
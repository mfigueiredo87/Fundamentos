# modulo pprint
import pprint


filmeDicionario = {
    "inception": {
        "titulo": "Inception",
        "ano": 2010,
        "diretor": "Christopher Nolan",
        "avaliacao": 8.8,
        "generos": ["Ação", "Ficção Científica", "Suspense"]
    },
    
    "matrix": {
        "titulo": "Matrix",
        "ano": 1999,
        "diretor": "Lana Wachowski, Lilly Wachowski",
        "avaliacao": 8.7,
        "generos": ["Ação", "Ficção Científica"]
    },
    
    "interstellar": {
        "titulo": "Interstellar",
        "ano": 2014,
        "diretor": "Christopher Nolan",
        "avaliacao": 8.6,
        "generos": ["Aventura", "Drama", "Ficção Científica"]
    },
    
    "2012": {
        "titulo": "2012",
        "ano": 2009,
        "diretor": "Roland Emmerich",
        "avaliacao": 6.4,
        "generos": ["Ação", "Aventura", "Ficção Científica"]
    }
}

pp = pprint.PrettyPrinter(depth=4)
pp.pprint(filmeDicionario)

#buscar informacao dentro de um dicionario aninhado
print("Título do filme Inception: \n", filmeDicionario["inception"]["titulo"])

#adicionar um novo item no dicionario aninhado
filmeDicionario["2012"]["elenco"] = ["John Cusack", "Chiwetel Ejiofor", "Amanda Peet"]
print("Dicionário atualizado: \n", filmeDicionario)

#excluir um item do dicionario aninhado
del filmeDicionario["2012"]["elenco"]
pp.pprint(filmeDicionario)
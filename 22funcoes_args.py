"""
Quando usar o args? 
R.
Os argumentos sao passados como uma tupla
kwargs - alem dos valores podemos passar tambem as respectivas chaves para cada argumento
- os argumentos sao passados como um dicionario
"""
# soma de numeros
def sum(*num):
    sum_total = 0
    for n in num:
        sum_total += n
        print (f"Soma é: {sum_total}")
sum(7)
sum(7,9,15)
sum(5,6,8,20,41,53)

#quando precisar de uma chave ou propriedade
#apresentacao de cursos
def presentation(**data):
    for key, value in data.items():
        print(f"{key} - {value}")
print("Lista de Cursos:")
presentation(name="Python", category="Backend", level="Iniciante")
presentation(name="Visao Computacional com Python", category="IA", level="Avancado")
presentation(name="Dashboards com Dash", category="Data Science", level="Intermediario")
presentation(name="Django", category="Frontend", level="Avancado")
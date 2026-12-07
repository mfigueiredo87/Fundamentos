filmeSet = {"Matrix", 
              "Lagrimas do Sol", 
              "A Luta do Poder", 
              "Combate Mortal", 
              "Velocidade Furiosa 8"}

print(type(filmeSet))

# buscar o tamanho do set
print("Tamanho do set: \n", len(filmeSet))

# True e 1 sao considerados iguais, assim como False e 0
setExemplo ={"Matrix", True, 1, False, 0}
print("Set exemplo: \n", setExemplo)

#adicionar item de outro set
filmeSet.update(setExemplo)
print("Set atualizado: \n", filmeSet)

#remover item do set
filmeSet.remove("Matrix")
filmeSet.discard("Velocidade Furiosa 8")
print("Set atualizado: \n", filmeSet)
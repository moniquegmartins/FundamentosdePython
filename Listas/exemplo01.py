#Cada item de uma lista representa um indice
#Toda listagem em qualuqer linguagem de programação sempre inicia no número 0

#----------------------------------------------
# nomes = ["Nicolas", "Brenda", "Eduardo"]
#Nicolas = 0
#Brenda = 1
#Eduardo = 2

#----------------------------------------------
# aleatorios = [1.45, 34, "teste"]




#-----------MANIPULAÇÃO DE LISTAS-----------#

#Criar uma lista
frutas = ["Maça", "Banana", "Abóbora", "Tomate", "Morango"]

print(frutas) # Imprime a lista inteira normal

print(*frutas) # Imprime somente os itens da lista

print(*frutas, sep =", " ) #Separar os itens na lista com ,

print(f"A fruta do índice 2 é: {frutas[2]}") #Imprime e informa qual item está em no índice


#Adicionar um item no FIM DA LISTA
frutas.append("Pera")
print(frutas)

#Incluir um item em qualquer lugar da lista
frutas.insert(0, "Carambola")
print(frutas)

#Remover um item da lista
frutas.remove("Banana")
frutas.pop(0) #Remover pelo número do índice
print(frutas)

#Mostra em ordem alfabetica
frutas.sort() #Prioriza as letras maiusculas 
frutas.sort(key=str.lower) #Prioriza tudo
print(frutas)

#Imprimie e mostra a quantidade de itens na lista
print(len(frutas)) 


#Trabalhando com lista e laço
itens_compra = ["arvore de natal", "bolinhas", "pisca pisca"]

for item in itens_compra :
    print(item)
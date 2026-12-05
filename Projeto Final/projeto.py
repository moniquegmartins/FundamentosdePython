import random

receitas = {
    "Macarronada" : ["macarrão", "molho de tomate", "queijo"],#lista de valores
    "Aroz de forno" : ["arroz", "bacon", "queijo"],
    "Sopa de legumes" : ["cenoura", "couve", "macarrão", "bacon"],
    "Tapioca" : ["leite condensado", "coco ralado"],
    "Omelete" : ["ovo", "lemon peper"]
}

#Função 1: Sortear os pratos conforme o número de dias
def sortear_cardapio(dias):
    #random.sample -> sorteia sem repetir
    #list(receitas) -> Pega apenas as CHAVES da "receitas"
    return random.sample(list(receitas), dias)

#Função 2: Pegar o cardapio gerado/sorteado e salvar em um .txt
def salvar(cardapio):
    with open("semana.txt", "w", encoding="utf-8") as arquivo:
        #\n -> pula para linha de baixo
        arquivo.write("CARDAPIO DA SEMANA\n")

        for prato in cardapio:
            arquivo.write(f"Prato: {prato} \n")



try:
    dias_inseridos_pelo_usuario = int(input("Quantos dias vamos planejar?"))
    #Usando minha função sortear_cardapio
    cardapio = sortear_cardapio(dias_inseridos_pelo_usuario)

    salvar(cardapio)



except ValueError:
    print("Xiiii deu errado ein 🙁😱")
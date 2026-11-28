#Cria um menu de opções
#Escolha uma opção:
    # 1) Soma Total
    # 2) Tabuada

#Limpar tela com Python
import os
os.system("cls" if os.name == "nt" else "clear")

#Cabeçalho
print("******************************")
print("|       Programa Menus       |")
print("|           Python           |")
print("|         Versão 1.0         |")
print("******************************")
print()
print()

#Desenha o menu
print("Escolha uma opção")
print("\t 1) Soma Total")
print("\t 2) Tabuada")

#Captura a opção que o usuário digitar
opcao = int(input("Opção: "))

if opcao == 1 :
    print("Você escolheu a opção 1")
    total = 0

    for x in range (1, 3):
        n = int(input("Digite um número: "))
        total = total + n

    print(f"Soma total: {total}")

else :
    print("Você escolheu a opção 2")

    numero = int(input("Digite um número: "))

    print(f"Tabuada do {numero}")
    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")
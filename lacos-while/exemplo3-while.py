#Cabeçalho
print("******************************")
print("|       Programa Python      |")
print("|         Versão 1.0         |")
print("******************************")
print()
print()

opcao = -1

while opcao != "0" :
    print("Menu:")

    print("1) Opção 1")
    print("2) Opção 2")
    print("3) Opção 3")
    print("4) Opção 4")
    print("0) Sair")
    opcao = int(input("Digite uma opção: "))

    if opcao == 1:
        print("Digitou a Opção 1")

    elif opcao == 2:
        print("Digitou a Opção 2")

    elif opcao == 3:
        print("Digitou a Opção 3")

    elif opcao == 4:
        print("Digitou a Opção 4")

    elif opcao == 0:
        print("Digitou a Opção 0")

    else:
        print("Opção Inválida")

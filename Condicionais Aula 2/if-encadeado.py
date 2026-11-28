#Programa viagem ao parque

#Cabeçalho
print("*****************************************")
print("|       Programa Viagem ao Parque       |")
print("|                 Python                |")
print("|               Versão 1.0              |")
print("*****************************************")
print()
print()

print("Menu:")

print("\t1) Carro Próprio")
print("\t2) Uber")
print("\t3) Carona")
print("\t4) Ônibus")
print("\t5) Moto")
print ("\t6) Bicicleta")

opcao = int(input("Opção:"))

#Informa a opção escolhida pelo usuário
if opcao == 1 :
    print("Você escolheu ir ao parque de carro próprio")

elif opcao == 2 :
    print("Você escolheu ir ao parque de uber")

elif opcao == 3 :
    print("Você escolheu ir ao parque de carona")

elif opcao == 4:
    print("Você escolheu ir ao parque de ônibus")

elif opcao == 5:
    print("Você escolheu ir ao parque de moto")

elif opcao == 6:
    print("Você escolheu ir ao parque de bicicleta")

else:
    print("Opção Inválida")
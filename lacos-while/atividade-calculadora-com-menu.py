print("*********************************************")
print("|        Programa Calculadora com menu      |")
print("|                Versão 1.0                 |")
print("*********************************************")
print()
print()
def saudacao():
    print("Olá, Boa tarde 🥱")

#Funções
def somar(n1, n2):
    return n1 + n2

def subtrair (n1, n2):
    return n1 - n2

def multiplicar (n1, n2):
    return n1 * n2

#Calculadora
opcao = -1

while opcao != 0:
    print("Menu")
    print("\t1) Soma")
    print("\t2) Subtração")
    print("\t3) Multiplicação")
    print("\t4) Divisão")
    print("\t0) Sair")
     
    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        print("Você escolheu a opção: SOMA")
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o segundo número: "))
        
        resultado = somar(n1,n2)
        print(f"Resultado da soma é: {resultado:.2f}")

    elif opcao == 2:
        print("Você escolheu a opção: SUBTRAÇÃO")
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o segundo número: "))

        resultado = subtrair(n1, n2)
        print(f"Resultado da subtração é: {resultado:.2f}")

    elif opcao == 3:
        print("Você escolheu a opção: MULTIPLICAÇÃO")
        n1 = float(input("Digite o primeiro número: "))
        nu2 = float(input("Digite o segundo número: "))

        resultado = multiplicar (n1, n2)
        print(f"Resultado da multiplicação é: {resultado:.2f}")

    elif opcao == 4:
        print("Você escolheu a opção: DIVISÃO")
        numero1 = float(input("Digite o primeiro número: "))
        numero2 = float(input("Digite o segundo número: "))

        if numero2 == 0:
            print("Aviso: Não é possível dividir por zero!")
        else:
             resultado = numero1 / numero2
             print(f"Resultado da divisão é: {resultado:.2f}")
    
    elif opcao == 0:
        print("Calculadora encerrada.")
    
    else:
        print("Opção Inválida")


saudacao()

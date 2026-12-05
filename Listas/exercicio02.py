# Peça ao usuário 4 números, guarde numa lista e mostre a soma

#Lista vazia
numeros = []
soma = 0

for i in range(4):
    num = int(input("Digite um número: "))
    numeros.append(num)


print("A lista: ", numeros)
# Somar todos os números da lista
print("A soma dos números é: ", sum(numeros))
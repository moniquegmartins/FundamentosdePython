#Crie uma função com o nome que quiser que print qualquer coisa

#Definição das funções
def saudacao():
    print("Olá!")

def minhaFuncao():
    print("Eu sou uma nova função!")

def imprimeNome(nome):
    print(f"Nome informado: {nome}")

def nomeCompleto(nome, sobrenome):
    print(f"Nome: {nome}")
    print(f"Sobrenome: {sobrenome}")
    print(f"Nome completo: {nome} {sobrenome}")


#Crie uma função dobro que receba um númeroo e imprime o seu dobro
def dobroUm(n):
    print(f"O dobro de {n} é: {n * 2} ")


#Imprima o dobro de um número através do retorno da função dobro
def dobroDois(n):
    return n * 2

#Função com retorno
def devolveLivro(livro):
    return f"Devolução: {livro}"

#Código do programa
saudacao()
minhaFuncao()
imprimeNome("Monique")
nomeCompleto("Monique", "Gomes Martins")
dobroUm(50)

dobroNumero = dobroDois(7)
print(f"O dobro é: {dobroNumero}")

devolucao = devolveLivro("Ação sob fogo")
print(devolucao)   

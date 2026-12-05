alunos = ["Brenda", "Thiago", "Kelvyn"] #Lista

aluna = {"nome" : "Brenda", "idade": 25, "nota": 10 } #chave: valor

aluno = {"nome" : "Thiago", "idade": 20, "nota": 9.9 }

#O get serve para consultar alguma informações especifica
print(aluna.get("idade"))

#Tras todos os valores do dicionario
print(aluno.items())

for chave, valor in aluno.items():
    print(chave, "->", valor)



#Lista de Dicionarios
alunos = [
    {"nome" : "Brenda", "idade": 25, "nota": 10},
    {"nome" : "Thiago", "idade": 20, "nota": 9.9},
    {"nome" : "Kelvyn", "idade": 22, "nota": 9.5}
]

for i in alunos:
    print(i["nome"], "tirou a nota: ", i["nota"])
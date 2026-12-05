# Crie uma agenda (dicionário) com 3 contatos (nome → telefone). Peça um nome ao usuário e mostre o telefone; se não existir, mostre "Contato não encontrado" (dica: use .get()).


nome = input("Digite um nome: ")

agenda = {
    "Monique": "11 94317-2343",
    "Wagner": "11 93077-5307",
    "Elizabete": "11 97526-6830"
}

telefone = agenda.get(nome, "Contato não encontrado")

print(telefone)

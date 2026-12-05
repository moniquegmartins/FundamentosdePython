# Crie um dicionário de um produto (nome, preço, estoque). Aumente o preço em 10% e adicione a chave "categoria".

produto = {
    "nome": "GTA6",
    "preço": 450,
    "estoque": 100
}

produto["preço"] = round(produto["preço"] * 1.10)

produto["categoria"] = "Jogo"

print(f"Nome: {produto['nome']}")
print(f"Preço: R$ {produto['preço']}")
print(f"Estoque: {produto['estoque']} unidades")
print(f"Categoria: {produto['categoria']}")
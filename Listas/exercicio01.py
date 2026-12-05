# Crie uma lista com 5 frutas. Adicione mais uma no final, remova a segunda e mostre a lista final.

frutas = ["Morango", "Abacate", "Uva", "Melancia","Kiwi"]

frutas.append("Melão")
frutas.pop(1) # Ou frutas.remove("Abacate")
print(*frutas, sep =", " )
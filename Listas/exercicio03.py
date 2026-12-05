#  Dada a lista [3, 8, 1, 9, 4, 7], crie uma nova lista só com os números maiores que 5 (dica: use for e if).


numeros = [3, 8, 1, 9, 4, 7]
maiores = []

for num in numeros:
    if num > 5:
        maiores.append(num)

print(f"Números maiores que 5: {maiores}")

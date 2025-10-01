#contador de vocales#
palabra = input("ingrese una palabra:")
vocales = {"a":0, "e":0, "i":0, "o":0, "u":0}
for letra in palabra.lower():
    if letra in vocales:
        vocales[letra] += 1

total= sum(vocales.values())
print(f"total de las vocales{vocales}")
for v, cantidad in vocales.items():
    print(f"{v}: {cantidad}")


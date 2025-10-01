print("*------LISTA DE COMPRAS------*")
lista = []
while True:
    producto = (input("ingrese el producto (escriba salir para terminar el programa): "))

    if producto.lower()=="salir":
        break
    lista.append(producto)

print("tu lista de compras es: ", lista)
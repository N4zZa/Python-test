import random
print("descobre el numero del 1 al 20")
secreto=random.randint(1,20)
#me falto una variable (secreto)
while True: 
    numero = int(input("ingresa el numero:"))
    
    if numero==secreto:
        print("gano")
        break
    elif numero>secreto:
        print("muy alto, intenta de nuevo")

    else: 
        print("muy bajo, intenta de nuevo")

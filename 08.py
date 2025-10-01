import string
import random

print("Generador de contraseñas")
rango= int(input("ingrese el rango que quiere la contraseña:"))
caracteres = string.ascii_letters + string.digits + string.punctuation

# Generar una contraseña de 10 caracteres
contraseña = "" .join(random.choice(caracteres) for i in range(rango))

print("Tu contraseña aleatoria es:", contraseña)

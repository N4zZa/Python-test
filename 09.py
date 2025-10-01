print("*---convertor de ARS a USD---*")

cotizacion = float(input("ingrese la cotizacion del dolar:"))
pesos=float(input("ingrese sus ARS(en caso de no tener ARS pong 0):"))
while True:

    if pesos !=0 :
    resultado= pesos/cotizacion
    print(f"${pesos:.2f} ARS son ${resultado:.2f} USD al tipo de cambio {cotizacion}")
    else:
    dolares= floar(input("ingrese sus USD:"))
    resultado= dolares*cotizacion
    print(f"${dolares:.2f} USD son ${resultado:.2f} ARS al tipo de cambio {cotizacion}")

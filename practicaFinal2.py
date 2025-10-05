print("Bienvenido al programa conversor de medidas")

pulgada = 2.54
continuar = "s" #variable que controla bucle


while continuar.lower() == "s":

    print("Seleccioná unidad medida origen a convertir (sólo número de opción)")
    print("1. Pulgada")
    print("2. Centímetros")
   
    medida_origen = int(input("Opcion Elegida: "))

    print("Seleccioná unidad medida destino a convertir (sólo número de opción)")
    print("1. Pulgada")
    print("2. Centímetros")

    medida_destino = int(input("Opcion Elegida: "))
  

    if medida_origen == 1 and medida_destino == 2:  # pulgada a centimetro
        longitud = float(input("ingresá longitud a convertir: "))
        convertido = longitud * pulgada
        print("La medida ingresada equivale a ", convertido, "centímetros" )
    elif medida_origen == 2 and medida_destino == 1: # centimetro a pulgada
         longitud = float(input("ingresá longitud a convertir: "))
         convertido = longitud / pulgada
         print("La medida ingresada equivale a ", convertido, "pulgadas" )
    else:
        print("la opción no es correcta")
        continuar = input("Indicá si querés hacer otra conversión (s/n)")
        continue #el comando saltea el restante del código

    continuar = input("Indicá si querés hacer otra conversión (s/n)")

print("Gracias por usar el conversor")

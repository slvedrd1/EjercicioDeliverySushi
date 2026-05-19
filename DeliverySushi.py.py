#constantes de precios
pikachu = 4500
otaku = 5000
pulpo = 5200
anguila = 4800
#contadores
Contpika = 0
Contotaku = 0
contPulp = 0
contAng = 0
contotal= 0
#acumulador de compra, descuento de codigo y totalfinal mas descuento
Acumulador = 0
descucodigo = 0
totalFinal = 0


while True:
    print("=== MENU SUSHI ===")
    print("1. Pikachu Roll $4500")
    print("2. Otaku Roll $5000")
    print("3. Pulpo Venenoso Roll $5200")
    print("4. Anguila Electrica $4800")
    print("5. Detalle de su compra")
    print("6. Codigo de descuento")
    print("7. Salir")
   
    try:
        opcionMenu = int(input("Ingrese que desa llevar (1-4): "))
    except:
        print("Error, opcion invalida!")
        continue

   
    if opcionMenu == 1:
        Contpika += 1
        Acumulador += pikachu
    
    elif opcionMenu == 2:
        Contotaku += 1
        Acumulador += otaku

    elif opcionMenu == 3:
        contPulp += 1
        Acumulador += pulpo

    elif opcionMenu == 4:
        contAng += 1
        Acumulador += anguila

    elif opcionMenu == 5:
       
        print("TOTAL DE PRODUCTOS: ",contotal)
        print("********************")
        print("Pikachu rolls: ",Contpika)
        print("Otaku roll: ",Contotaku)
        print("Pulpo venenoso: ",contPulp)
        print("Anguila electrica: ",contAng)
        print("********************")
        print("Sub total: ",Acumulador)
        print("Descuento por codigo: ",descucodigo)
        print("Total: ",totalFinal)

    elif opcionMenu == 6:


       while True:   
        codigoDesc = input("Tiene codigo de descuento?/si no tiene presione (X) para volver al menu?: ")
      
        if codigoDesc == "soyotaku":
            descucodigo = Acumulador * 0.1
            totalFinal = Acumulador - descucodigo
            break
        else:
            if codigoDesc == "x":
                print("Volviendo al menu..")
                break
            
    elif opcionMenu == 7:
        print("Saliendo..")
        break   

    if totalFinal == 0:
        totalFinal = Acumulador

    contotal = Contpika + Contotaku + contPulp + contAng         


print("TOTAL DE PRODUCTOS: ",contotal)
print("********************")
print("Pikachu rolls: ",Contpika)
print("Otaku roll: ",Contotaku)
print("Pulpo venenoso: ",contPulp)
print("Anguila electrica: ",contAng)
print("********************")
print("Sub total: ",Acumulador)
print("Descuento por codigo: ",descucodigo)
print("Total: ",totalFinal)            








            
      




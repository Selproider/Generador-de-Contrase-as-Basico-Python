import random
import time

caracteres = ["+","-","/","*","!","&","$","¡","#","?","=","@",
"a","b","c","d","e","f","g","h","i","j","k","l","n","o","p","q",
"r","s","t","u","v","w","x","y","z","A","B","C","D","E","F","G",
"H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W",
"X","Y","Z","1","2","3","4","5","6","7","8","9","0"]

usuario = input("¿Desea conseguir una contraseña? (si/no)")
if usuario == "si":
    # codigo
    print("Entrando en modo Crear Contraseña ...")
    time.sleep(2)
    tamano = int(input("Escoga un número de tamaño de caracteres para su contraseña (entre 5 y 10)"))

    if (tamano) < 5 or (tamano) > 10:
        print("Error")
    else:
        time.sleep(0.2)
        contrasena_usuario = ""
        print("Creando contraseña ...")

        for i in range(tamano):
            time.sleep(0.6)
            contrasena_usuario += random.choice(caracteres)
            time.sleep(0.5)
        print("Contraseña creada con exito")
        time.sleep(0.1)
        print("Su contraseña es:", contrasena_usuario)
        
        mostar = input("")
        if mostar == 'ver mi contraseña':
            print("Tu contraseña es:", contrasena_usuario)

if usuario == "no":
    print("Cerrando programa")

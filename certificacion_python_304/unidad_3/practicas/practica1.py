def crear_archivo():
    try:
        with open("datos.txt","x",encoding="utf-8") as archivo:
            archivo.write(input("Inserta tu nombre:"))
            archivo.write(input("Inserta tu grupo:"))
            archivo.write(input("Inserta tu promedio:"))
            print("Archivo creado")
    except FileExistsError:
        print("El archivo ya existe")
def leer_archivo():
    with open("datos.txt","r",encoding="utf-8") as archivo:
     archivo.seek(0)
     for linea in archivo:
        print(linea.rstrip("\n"))
print("1.Crear archico")
print("2.Leer archico")
opcion=int(input("Introduce tu opcion (1/2):"))
if opcion==1:
    crear_archivo()
else:
    leer_archivo()
def convertir(texto):
    try:
        centimetros = float(texto)
    except ValueError:
        print("Dato invalido")
    else:
        print("Metros: ", centimetros/100)
convertir("250")
convertir("dos")
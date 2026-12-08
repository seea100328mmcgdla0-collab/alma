for entregas in ("12", "doce", "0", "101", "25", "8", "3.5", "1", "100"):
    print(f"Total de entregas: ",{entregas})
    try:
        numero = float(entregas)
        numeros = int(entregas)
        print(f"convertido:",{numero,numeros})
    except ValueError:
        print("No se puede convertir")
print("Fin del programa")    
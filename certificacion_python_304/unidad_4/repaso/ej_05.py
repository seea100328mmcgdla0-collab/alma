"""Generando una excepcion---Alma Abigail Segundo Eduardo---"""
entradas =("12","doce","0","101","25","8","3.5","1","100")
total_piezas = 0
entradas_aceptadas = 0
for texto in entradas:
    try:
        cantidad=int(texto)
    except ValueError:
        print("Rechazado")
    else:
        if 1 <= cantidad <= 100:
            print("Aceoptada")
            total_piezas += cantidad
            entradas_aceptadas += 1
        else:
            print("Rechazada por numero fuera de rango")
    finally:
        print("Fin del intento")

print("Total de piezas:", total_piezas)
print("Numero de entradas aceptadas:",entradas_aceptadas)
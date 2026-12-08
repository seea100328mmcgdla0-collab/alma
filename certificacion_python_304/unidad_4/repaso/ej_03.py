def repartir(total,texto):
    try:
        return total / int(texto)
    except ValueError as error:
        print(f"Erorr del valor: ",error)
    except ZeroDivisionError:
        print("No se puede dividir entre cero")
    return None
print(repartir(20,"5"))
print(repartir(20,"0"))
print(repartir(20,"5.5"))
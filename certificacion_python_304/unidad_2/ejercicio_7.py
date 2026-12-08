def calcular(precio1,precio2,precio3):
    calcular=(precio1 + precio2 + precio3)
    return calcular
def calcular_iva(calcular):
    calcular_iva = (calcular * 0.16)
    return calcular_iva
def venta_total(calcular,calcular_iva):
    venta_total = (calcular + calcular_iva)
    return venta_total
subtotal=calcular(100,200,300)
iva=calcular_iva(subtotal)
total=venta_total(subtotal,iva)
print("venta sin iva", subtotal)
print("iva:",iva)
print("venta mas el iva:", total)
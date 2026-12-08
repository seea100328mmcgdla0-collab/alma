#Definir texto base con {}
plantilla="{}|subtotal|{:.2f}"
cliente="Alma"
subtotal=300.60
exprresion=plantilla.format(cliente,subtotal) 
print(exprresion)
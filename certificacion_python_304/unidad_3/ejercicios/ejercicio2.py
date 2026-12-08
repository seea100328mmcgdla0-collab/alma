#Guardar el texto "Teclado" en la variable
Producto="Teclado"
#Declaramos la variable precio y le asignamos 83.30
Precio=83.30
#Declaramos la variable total
Total=Precio*3
#Declaramos la variable descuento
Descuento=0.15
Des=Total*Descuento
#Mostramos el resultado en pantalla
print(f"{Producto}:${Total:.2f}")
#Mostramos el resultado en pantalla con f-string y .format
print("{}:${:.2f}".format(Producto,Total))
print("Descuento:",format(Descuento,".0%"))
print("{}:${:.2f}".format(Producto,Des))
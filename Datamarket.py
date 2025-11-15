registro = []
print("Bienvenidos al super mercado DataMarket")

cantidad_productos = int(input("Ingresa la cantidad de productos "))

while cantidad_productos <= 0:
        print("Ingresa un valor valido")
        cantidad_productos = int(input("Ingresa la cantidad de productos "))

valor_total = 0
        
for i in range(cantidad_productos):
    nombre = input("Ingresa el nombre del producto: ")
    precio = int(input("Ingresa el precio del producto "))
    cantidad = int(input("Ingresa la cantidad "))
    vencido = input("Este producto esta vencido? si/no ").lower()

    if vencido == "no":
        producto = {"nombre": nombre, "precio": precio, "vencido": vencido, "cantidad": cantidad}
        registro.append(producto)

        valor_total += precio * cantidad
        print("El producto se guardo correctamente ya que no esta vencido")
    else:
         print("El producto no se puedo guardar pq esta vencido")   

print(f"El costo total de los productos es: {valor_total}")
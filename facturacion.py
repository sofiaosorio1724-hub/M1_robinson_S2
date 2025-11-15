invoices = int(input("¿Cuantas facturas deseas ingresar?: "))

for i in range(1, invoices + 1):
    print(f"Factura {i}: ")
    customer = input("Ingresa el nombre del cliente")
    value = float(input("Ingresa el valor de la factura: "))
    data = input("Tu factura es normal o premium?: ").lower()

    total_normal = 0
    total_premium = 0

    if data == "normal":
        total_normal += value * 0.95
        print("Recibiras un descuento del 5%")
        print(f"Valor por ser cliente normal: {total_normal:,.0f}")
    elif data == "premium":
        total_premium += value * 0.80
        print("Recibiras un descuento del 10%")
        print(f"Valor por ser cliente premium: {total_premium:,.0f}")

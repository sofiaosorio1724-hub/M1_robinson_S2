register = []
promedio = 0

employees = int(input("Ingresa el numero de empleados: "))

for i in range(1,employees + 1):
    print(f"Empleado {i}")
    name = input("Digita el nombre: ")
    
    while True:
        sell = int(input("Ingresa el numero de ventas al mes: "))

        if sell < 0 or sell > 999:
            print("El numero de ventas no puede ser menos a 0 ni superar los 3 digitos")
        else:
            break
        

    average += sell 

    if average >= 6:
        calification = "Excelente"

    elif 3 < average < 5.9:
        calification = "Bien"

    elif average < 3:
        calification = "Bajo rendimiento"

    data = {"employees": i,
            "sell": sell,
            "calification": calification
    }

    register.append(data)

    print(f"Nombre:{name}, Ventas: {sell}, Calificacion: {calification}")
    
overall_average = average / employees

for i in register:
    print(i)

print(f"Promedio general {overall_average}")
options = {
    "Normal": 0, 
    "Express": 0,
    "Urgente": 0
}

quantity_of_packages = int(input("Escriba la cantidad de paquetes que desea ingresar: "))

for i in range (1, quantity_of_packages + 1):
    print(f"paquete {i}: ")
    print("Escoge el tipo de prioridad")
    print("\n1. Normal \n2. Express \n3. Urgente")

    option = input("option: ")

    match option:
        case "1":
            options["Normal"] += 1
        case "2": 
            options["Express"] += 1
        case "3":
            options["Urgente"] += 1

print(f"Normal: {options['Normal']}")
print(f"Express: {options['Express']}")
print(f"Urgente: {options['Urgente']}")

    
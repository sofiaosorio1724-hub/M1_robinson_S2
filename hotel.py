free_room = []
busy_room = []

quantity_rooms = int(input("Ingresa la cantidad de habitaciones: "))

for i in range(1,quantity_rooms + 1):
    print(f"habitacion {i}:")
    number_romms = int(input("Ingresa el numero de la habitacion: "))
    busy = input("Esta habitacion esta ocupada?: (S) (N): ").lower()

    if busy == "s":
        busy_room.append(number_romms)

    elif busy == "n":
      free_room.append(number_romms)

    print(f"Habitacion ocupada: {busy_room}")
    print(f"Habitacion libre: {free_room}")


    print(f"Libres: {len(free_room)}")
    print(f"Ocupadas: {len(busy_room)}")
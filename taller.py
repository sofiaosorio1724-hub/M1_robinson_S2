print("Bienvenido al taller especialistas con tu vehiculo")
vehicles = int(input("Ingresa la cantidad de vehiculos: "))
hour_value = 20000
piece_value = 50000

for i in range (1,vehicles + 1):
    print(f"Vehicle {i}: ")
    while vehicles < 0:
        print("Debes ingresar un numero valido")
    work_hours = int(input("Ingresa las horas de trabajo: "))
    changed_parts = int(input("Ingresa las piezas cambiadas: "))
    total_hours = work_hours * hour_value
    total_piece = changed_parts * piece_value
    

    print(f"Total por las horas de trabajo {total_hours:,.0f} y total por las piezas cambiadas {total_piece:,.0f} ")

    
    if changed_parts > 4 and work_hours > 10:
        print(f"El trabajose define bastante complejo ya que las horas de trabajo fueron {work_hours} y cambiamos {changed_parts} partes")
    

    elif changed_parts > 4:
        print("El trabajo de se define complejo ya que se cambiaron mas de 4 partes")
    

    elif work_hours > 10:
        print("El trabajo de se define complejo ya que la mano de obra fue mas de 10 horas")
   
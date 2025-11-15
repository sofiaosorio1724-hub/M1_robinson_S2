register = []

print("Bienvenido al gimnasio ProFit")
weekend = int(input("Ingresa cuantas semanas deseas registar: "))

while  weekend <= 0:
    print("Debes ingresar un numero valido")
    weekend = int(input("Ingresa cuantas semanas deseas registar "))

total_points = 0

for i in range (1, weekend + 1):
    days = int(input(f"Semana {i}: ¿Cuantos dias entrenaste esta semana? "))

    while days <= 0:
        print("Digita un valor valido")
        days = int(input(f"Semana {i}: ¿Cuantos dias entrenaste esta semana? "))
    if days >= 5:
        points = 10
        print("El gimnasio ProFit te regala +10 puntos por tu desempeño y constancia")
    
    elif 3 <= days <= 4:
        points = 5
        print("El gimnasio ProFit te regala +5 puntos por tu desempeño pero puedes mejorarlo") 

    elif days < 3:
        points = 2
        print("El gimnasio ProFit te regala +2 puntos por tu desempeño pero puedes mejorarlo")


    putotal_points += points
   
    data = {
    "Semanas registradas": i,
    "Dias registrados": days,
    "Puntaje total": points
    }

    register.append(data)

for i in register:
    print(f"Semana {i['Semanas registradas']}: {i['Dias registrados']} días  {i['Puntaje total']} puntos")

print(f"Los puntos totales obtenidos son {total_points}")
register = []
print("Bienvenidos a Cine Colombia")
movies = int(input("¿Cuantas peliculas hay?"))

while movies <= 0:
    print("Ingresa un valor mayor a 0")
    movies = int(input("¿Cuantas peliculas hay?"))


for i in range (1, movies + 1):
    duration = int(input(f"¿Cual es la duracion de la {i} pelicula"))

    while duration < 0:
        print("Digita un valor mayor a 0")
        duration = int(input(f"¿Cual es la duracion de la {i} pelicula"))
        
    if duration < 100:
        classification = "Corta"
        print("La duracion de la pelicula es Corta")

    elif 100 <= duration < 150:
        classification = "Media"
        print("La duracion de la pelicula es Media")

    elif duration >= 150:
        classification = "Larga"
        print("La clasificacion de la pelicula es Larga")

    data = {"peliculas": i, "duracion": duration, "clasificacion": classification}

    register.append(data)

for i in register:
    print(f"El numero de peliculas es: {i['peliculas']}, la duracion es: {i['duracion']} y la clasificacion es: {i['clasificacion']}")
register = []
print("Bienvenido a tu playlist")
songs = int(input("¿Cuantas canciones deseas ingresar: "))

while songs < 0:
    print("Debes ingresar un valor valido")
    songs = int(input("¿Cuantas canciones deseas ingresar: "))

for i in range (1, songs + 1):
    genre = input(f"Cancion {i}: Ingresa el genero musical: ").lower()

    data = {"songs": i, "genre": genre,}

    register.append(data)

genres = [item["genre"] for item in register] 
repeated = set()


for genre in genres:
    if genres.count(genre) > 1:
        repeated.add (genre)
    

if repeated:
    print(f"El genero repetido es {repeated}")
else:
    print("No hay ningun genero repetido")

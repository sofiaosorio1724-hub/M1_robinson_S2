print("Bienvenido al registro de las notas")
register = []

students = int(input("¿Cuantos estudiantes hay en tu curso? "))

for i in range (1, students + 1):
    print(f"Estudiante {i}")

    students_notes = []

    for j in range(1, 4):
        while True:
            note = float(input(f"Nota {j}: "))
            if 0.0 <= note <= 5.0:
                students_notes.append(note)
                break
            else:
                print("Debes ingresar una nota valida ")

    data = {"student": i,
            "notes": students_notes
    }

    register.append(data)


print("\nResultados: ")
for student in register:
    notas = student["notes"]
    promedio = sum(notas) / len(notas)
    
    print(f"\nEstudiante {student['student']}")
    print(f"Notas: {notas}")
    print(f"Promedio: {promedio:.2f}")

    if promedio >= 3.0:
        print("El estudiante aprobo la materia")
    else:
        print("El estudiante desaprobo la materia ")
    





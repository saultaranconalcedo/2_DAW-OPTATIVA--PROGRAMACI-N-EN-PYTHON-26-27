alumno = {
    "nombre": "Carlos",
    "edad": 20,
    "curso": "2º DAW",
    "ciudad": "Cádiz",
    "notas": [7, 8, 6, 9, 5]
}

print(alumno["nombre"])
print(alumno["edad"])
print(alumno["curso"])
print(alumno["ciudad"])
print(alumno["notas"][0])
print(alumno["notas"][-1])
print(alumno["notas"][:3])
print(alumno["notas"][::-1])

alumno["notas"][2] = 2


print(alumno)
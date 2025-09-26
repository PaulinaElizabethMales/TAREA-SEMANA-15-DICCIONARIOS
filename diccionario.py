# Crear el diccionario con información ficticia
informacion_personal = {
    "nombre": "Paulina Elizabeth Males",
    "edad": 24,
    "ciudad": "Quito",
    "profesion": "Desarrolladora de Software"
}

# Modificar el valor de ciudad
informacion_personal["ciudad"] = "Otavalo"

# Agregar un nuevo elemento para referirse a profesión
informacion_personal["especialidad"] = "Desarrollo Backend"

# Verificar si existe la clave "telefono"
if "telefono" not in informacion_personal:
    informacion_personal["telefono"] = "062-919-239"

# Eliminar la edad del diccionario
del informacion_personal["edad"]

# Mostrar resultado
print(informacion_personal)
# Se crea una variable 'edad' con el valor 17
edad = 17

# Se crea una variable 'permiso_parental' con valor True
# True indica que sí tiene autorización de los padres
permiso_parental = True

# Se evalúa una condición compuesta:
# (edad >= 18) → puede obtener la licencia sin condiciones adicionales
# (edad >= 16 and permiso_parental) → puede obtenerla si es menor de 18 pero tiene permiso
# El operador 'or' indica que basta con cumplir una de las dos condiciones
if (edad >= 18) or (edad >= 16 and permiso_parental):
    # Si se cumple alguna de las condiciones, se ejecuta este bloque
    print("Puedes obtener la licencia de conducir.")
else:
    # Si no se cumple ninguna condición, se ejecuta este bloque
    print("No cumples los requisitos para la licencia.")
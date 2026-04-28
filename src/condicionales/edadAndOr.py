# Se crea una variable 'edad' con el valor 16
edad = 16

# Se crea una variable 'permiso_padres' con valor True
# True indica que sí tiene autorización de los padres
permiso_padres = True

# Primer caso: si la persona tiene 18 años o más
if edad >= 18:
    # Puede obtener la licencia sin restricciones
    print('Puedes obtener la licencia de conducir.')

# Segundo caso: si tiene al menos 16 años y además permiso de los padres
elif edad >= 16 and permiso_padres:
    # Puede obtener la licencia con autorización
    print('Puedes obtener la licencia con permiso de tus padres.')

# Tercer caso: si tiene al menos 16 años pero NO tiene permiso
elif edad >= 16 and not permiso_padres:
    # No puede obtenerla sin autorización
    print('Necesitas el permiso de tus padres para obtener la licencia.')

# Caso final: si es menor de 16 años
else:
    # Es demasiado joven para conducir
    print('Eres demasiado joven para conducir.')
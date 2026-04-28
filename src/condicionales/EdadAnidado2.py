# Se crea una variable 'edad' con el valor 16
edad = 16

# Se crea una variable 'permiso_padres' con valor True
# True significa que sí tiene autorización de los padres
permiso_padres = True

# Primer condicional: verifica si la persona tiene 18 años o más
if edad >= 18:
    # Si es mayor de edad, puede obtener la licencia sin restricciones
    print('Puedes obtener la licencia de conducir.')

# Si no es mayor de edad
else:
    # Segundo condicional: verifica si tiene al menos 16 años
    if edad >= 16:
        
        # Tercer condicional: verifica si tiene permiso de los padres
        if permiso_padres:
            # Si tiene permiso, puede obtener la licencia con autorización
            print('Puedes obtener la licencia con permiso de tus padres.')
        else:
            # Si no tiene permiso, no puede obtener la licencia
            print('Necesitas el permiso de tus padres para obtener la licencia.')
    
    # Si es menor de 16 años
    else:
        # No puede conducir
        print('Eres demasiado joven para conducir.')
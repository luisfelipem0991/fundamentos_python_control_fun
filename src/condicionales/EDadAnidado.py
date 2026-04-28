# Se crea una variable 'edad' con el valor 30
edad = 30

# Se crea una variable 'estado_civil' con el valor 'soltero'
estado_civil = 'soltero'

# Primer condicional: verifica si la persona es mayor de edad
if edad >= 18:
    
    # Segundo condicional (anidado): se ejecuta solo si es adulto
    # Verifica si el estado civil es 'casado'
    if estado_civil == 'casado':
        # Si está casado
        print('Eres un adulto casado.')
    else:
        # Si no está casado (por ejemplo, soltero)
        print('Eres un adulto soltero.')

# Si la persona es menor de edad
else:
    print('Eres menor de edad.')
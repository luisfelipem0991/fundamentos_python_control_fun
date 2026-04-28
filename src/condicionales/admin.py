# Se crea una variable 'usuario' con el valor 'admin'
usuario = 'admin'

# Se crea una variable 'contrasena' con el valor '1234'
contrasena = '1234'

# Primer condicional: verifica si el usuario es correcto
if usuario == 'admin':
    
    # Segundo condicional (anidado): se evalúa solo si el usuario es válido
    # Verifica si la contraseña es correcta
    if contrasena == '1234':
        # Si ambas condiciones se cumplen
        print('Acceso concedido.')
    else:
        # Si la contraseña es incorrecta
        print('Contraseña incorrecta.')

# Si el usuario no es reconocido
else:
    print('Usuario no reconocido.')
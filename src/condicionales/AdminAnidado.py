# Se define la variable 'usuario' con el valor 'admin'
usuario = 'admin'

# Se define la variable 'contrasena' con el valor '1234'
contrasena = '1234'

# Primer condicional: verifica si el usuario ingresado es 'admin'
if usuario == 'admin':
    
    # Segundo condicional (anidado): solo se evalúa si el usuario es correcto
    # Verifica si la contraseña coincide con la esperada
    if contrasena == '1234':
        # Si la contraseña es correcta
        print('Acceso concedido.')
    else:
        # Si la contraseña es incorrecta
        print('Contraseña incorrecta.')

# Si el usuario no es 'admin'
else:
    print('Usuario no reconocido.')
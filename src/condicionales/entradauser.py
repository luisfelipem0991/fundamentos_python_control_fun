# Se solicita al usuario que introduzca una contraseña desde el teclado
# El valor ingresado se guarda en la variable 'contrasena'
contrasena = input("Introduce la contraseña: ")

# Se compara la contraseña ingresada con el texto "secreta123"
if contrasena == "secreta123":
    # Si la contraseña es correcta, se ejecuta este bloque
    # Muestra un mensaje de acceso permitido
    print("Acceso concedido.")
else:
    # Si la contraseña no coincide, se ejecuta este bloque
    # Muestra un mensaje de acceso denegado
    print("Contraseña incorrecta. Acceso denegado.")
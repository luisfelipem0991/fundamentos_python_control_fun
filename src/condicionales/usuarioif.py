# Se crea una variable 'usuario' con el valor "admin"
usuario = "admin"

# Se crea una variable 'contrasena' con el valor "1234"
contrasena = "1234"

# Primer condicional: verifica si el usuario es "admin"
if usuario == "admin":
    
    # Segundo condicional (anidado): se ejecuta solo si el primero se cumple
    # Verifica si la contraseña es correcta
    if contrasena == "1234":
        
        # Si ambas condiciones se cumplen, se muestra el mensaje
        print("Acceso concedido.")
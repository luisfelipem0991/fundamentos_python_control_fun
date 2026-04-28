# Se crea una lista llamada 'usuarios' que contiene varios diccionarios
# Cada diccionario representa un usuario con su nombre y rol
usuarios = [
    {"nombre": "Ana", "rol": "admin"},
    {"nombre": "Luis", "rol": "usuario"},
    {"nombre": "Marta", "rol": "moderador"}
]

# Se recorre la lista 'usuarios' uno por uno
for usuario in usuarios:

    # Se usa 'match' para evaluar el contenido del diccionario 'usuario'
    match usuario:

        # Caso 1: si el usuario tiene rol "admin"
        case {"rol": "admin"}:
            # Accede al nombre del usuario y muestra un mensaje
            print(f"{usuario['nombre']} tiene permisos de administrador.")

        # Caso 2: si el rol es "moderador"
        case {"rol": "moderador"}:
            print(f"{usuario['nombre']} puede moderar contenidos.")

        # Caso 3: si el rol es "usuario"
        case {"rol": "usuario"}:
            print(f"{usuario['nombre']} es un usuario regular.")

        # Caso por defecto: si no coincide con ninguno anterior
        case _:
            print(f"Rol de {usuario['nombre']} desconocido.")
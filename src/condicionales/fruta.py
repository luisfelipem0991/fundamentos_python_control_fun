# Se solicita al usuario que introduzca una fruta por teclado
# El valor ingresado se guarda en la variable 'fruta'
fruta = input("Introduzca una fruta: ")

# Se utiliza la estructura 'match', similar a un switch en otros lenguajes
# Sirve para comparar el valor de 'fruta' con varios casos posibles
match fruta:

    # Si el valor es "manzana"
    case "manzana":
        # Imprime el mensaje correspondiente
        print("La fruta es una manzana.")

    # Si el valor es "naranja"
    case "naranja":
        print("La fruta es una naranja.")

    # Si el valor es "plátano"
    case "plátano":
        print("La fruta es un plátano.")

    # Caso por defecto (cuando no coincide con ninguno anterior)
    case _:
        print("Fruta desconocida.")
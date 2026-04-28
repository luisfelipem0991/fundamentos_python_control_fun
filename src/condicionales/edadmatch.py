# Se crea una variable llamada 'edad' y se le asigna el valor 20
edad = 20

# Se usa la estructura 'match' para evaluar el valor de 'edad'
match edad:

    # Caso 1: se cumple si la edad es menor a 18
    # 'edad if ...' es una condición adicional (guard)
    case edad if edad < 18:
        print("Eres menor de edad.")

    # Caso 2: se cumple si la edad está entre 18 y 64
    case edad if edad >= 18 and edad < 65:
        print("Eres adulto.")

    # Caso 3: se cumple si la edad es 65 o más
    case edad if edad >= 65:
        print("Eres adulto mayor.")
# Se crea una variable 'punto' que guarda una tupla con coordenadas (x, y)
punto = (0, 0)

# Se usa 'match' para analizar el valor de la tupla 'punto'
match punto:

    # Caso 1: si el punto es exactamente (0, 0)
    case (0, 0):
        # Significa que está en el origen del plano cartesiano
        print("El punto está en el origen.")

    # Caso 2: si x = 0 y cualquier valor de y
    case (0, y):
        # 'y' captura el valor de la segunda coordenada
        # El punto está sobre el eje Y
        print(f"El punto está en el eje Y en y={y}.")

    # Caso 3: si cualquier valor de x y y = 0
    case (x, 0):
        # 'x' captura el valor de la primera coordenada
        # El punto está sobre el eje X
        print(f"El punto está en el eje X en x={x}.")

    # Caso 4: cualquier otro punto (x, y)
    case (x, y):
        # Captura ambas coordenadas
        print(f"El punto está en coordenadas x={x}, y={y}.")
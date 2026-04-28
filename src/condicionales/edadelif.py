# Se crea una variable llamada 'edad' y se le asigna el valor 45
edad = 45

# Se evalúa si la edad es menor a 18
if edad < 18:
    # Si se cumple, la persona es menor de edad
    print("Eres menor de edad.")

# Si no se cumple la condición anterior, se evalúa esta
elif 18 <= edad < 65:
    # Esta condición verifica si la edad está entre 18 y 64
    # (Python permite encadenar comparaciones de esta forma)
    print("Eres adulto.")

# Si ninguna de las condiciones anteriores se cumple
else:
    # Significa que la edad es 65 o más
    print("Eres mayor de 65 años.")
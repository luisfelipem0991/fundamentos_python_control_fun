# Se crea una variable llamada 'nota' y se le asigna el valor 87
nota = 87

# Se evalúa si la nota es mayor o igual a 90
if nota >= 90:
    # Si se cumple, la calificación es Sobresaliente
    print("Calificación: Sobresaliente")

# Si no se cumple la condición anterior, se evalúa esta
elif nota >= 80:
    # Si la nota está entre 80 y 89, es Notable
    print("Calificación: Notable")

# Si no se cumple la anterior, se evalúa esta
elif nota >= 70:
    # Si la nota está entre 70 y 79, es Aprobado
    print("Calificación: Aprobado")

# Si ninguna de las condiciones anteriores se cumple
else:
    # La nota es menor a 70, por lo tanto es Suspenso
    print("Calificación: Suspenso")
# Se crea una variable 'a' con valor True (verdadero)
a = True

# Se crea una variable 'b' con valor False (falso)
b = False

# Se crea una variable 'c' que es el resultado de 'not b'
# 'not' invierte el valor → como b es False, c será True
c = not b

# Se evalúa una expresión lógica:
# 'and' tiene mayor prioridad que 'or', por lo tanto:
# primero se evalúa: b and c
# luego se evalúa: a or (resultado anterior)
resultado = a or b and c

# Se imprime el valor de la variable 'resultado'
print(resultado)  # Imprime True


# Se evalúa una expresión lógica con paréntesis
# (a or b) se evalúa primero por los paréntesis
# Luego el resultado se combina con 'and c'
resultado = (a or b) and c

# Se imprime el valor final de la expresión
print(resultado)  # Imprime True
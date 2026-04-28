# Se crea una variable 'saldo' con el dinero disponible en la cuenta
saldo = 300

# Se crea una variable 'retiro' con el monto que se desea retirar
retiro = 500

# Se verifica si el saldo es suficiente para realizar el retiro
if saldo >= retiro:
    # Si hay suficiente dinero, se descuenta el retiro del saldo
    saldo -= retiro

    # Se muestra un mensaje indicando que el retiro fue exitoso
    print("Retiro exitoso.")

    # Se muestra el nuevo saldo usando un f-string (formato de texto)
    print(f"Nuevo saldo: {saldo}")
else:
    # Si no hay suficiente dinero, se ejecuta este bloque
    # Se informa que no se puede realizar el retiro
    print("Fondos insuficientes.")

    # Se muestra el saldo actual
    print(f"Saldo actual: {saldo}")
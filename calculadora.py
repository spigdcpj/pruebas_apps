# Pide al usuario una operación (suma, resta, multiplicación, división) y dos números.
# Ejecute la operación y muestre el resultado.
# Debe repetirse hasta que el usuario escriba "salir" como operación.

while True:
    operacion = input("Ingrese la operación (suma, resta, multiplicación, división): ")
    if operacion == "salir":
        break
    if operacion not in ["suma", "resta", "multiplicacion", "division"]:
        print("Operación no válida")
        continue
    try:
        numero1 = float(input("Ingrese el primer número: "))
    except ValueError:
        print("Error: El primer número no es un número")
        continue
    try:
        numero2 = float(input("Ingrese el segundo número: "))
    except ValueError:
        print("Error: El segundo número no es un número")
        continue
    if operacion == "suma":
        resultado = numero1 + numero2
    elif operacion == "resta":
        resultado = numero1 - numero2
    elif operacion == "multiplicacion":
        resultado = numero1 * numero2
    elif operacion == "division":
        if numero2 == 0:
            print("Error: División por cero")
            continue
        resultado = numero1 / numero2
    else:
        print("Operación no válida")
        continue
    print(f"El resultado de la operación es: {resultado}")
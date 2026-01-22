# Crea un loop para preguntar por un numero del 1 al 50 y muestra el FizzBuzz para ese numero.
# El loop debe repetirse hasta que el usuario escriba "salir".

while True:
    entrada = input("Ingrese un numero del 1 al 50: ")
    if entrada == "salir":
        break
    try:
        numero = int(entrada)
    except ValueError:
        print("Error: Debe ingresar un número o 'salir'")
        continue
    if numero < 1 or numero > 50:
        print("Error: El numero debe ser del 1 al 50")
        continue
    # Recorrer números del 1 al 50. Si el número es múltiplo de 3, imprimir "Fizz"; de 5, imprimir "Buzz"; de ambos, "FizzBuzz"; si no, el número.
    if numero % 3 == 0 and numero % 5 == 0:
        print("FizzBuzz")
    elif numero % 3 == 0:
        print("Fizz")
    elif numero % 5 == 0:
        print("Buzz")
    else:
        print(numero)

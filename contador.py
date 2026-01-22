# Programa para contar palabras en un archivo de texto
import os
# 1. Pedir al usuario la ruta de un archivo de texto
archivo = input("Introduce la ruta del archivo de texto: ")
# Normalizar la ruta para manejar correctamente las barras invertidas de Windows
archivo = os.path.normpath(archivo.strip().strip('"').strip("'"))
# 2. Leer el contenido del archivo
try:
    with open(archivo, 'r', encoding='utf-8', errors='ignore') as f:
        contenido = f.read()
except FileNotFoundError:
    print(f"El archivo {archivo} no existe.")
    exit(1)
except UnicodeDecodeError:
    # Si UTF-8 falla, intentar con latin-1
    try:
        with open(archivo, 'r', encoding='latin-1') as f:
            contenido = f.read()
    except Exception as e:
        print(f"Error al leer el archivo: {e}")
        exit(1)
# 3. Separar en palabras
palabras = contenido.split()
# 4. Contar número total de palabras.
print(f"El archivo tiene {len(palabras)} palabras.")
# 5. Mostrar las 10 palabras más frecuentes y su conteo.
from collections import Counter
palabras_frecuentes = Counter(palabras).most_common(10)
print("\nLas 10 palabras más frecuentes son:")
for palabra, conteo in palabras_frecuentes: #most_common(10) devuelve una lista de tuplas (palabra, conteo)
    print(f"{palabra}: {conteo}")   #imprime las 10 palabras más frecuentes y su conteo


#Salida:
#Introduce la ruta del archivo de texto: texto.txt
#El archivo tiene 100 palabras.
#Las 10 palabras más frecuentes son:
#hola: 10
#mundo: 10
#python: 10
#es: 10
#una: 10
#buena: 10
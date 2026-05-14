# en esta seccion trabajaon el print
print("Hola mundo.")

# Como argumentos especiales para print tenemos end y sep
# primero trabajmos con sep
print("Hola", "mundo", sep="-")  # sep es el separador entre los argumentos

# Segundo trabajamos con end
print("Hola", "mundo", end="!!!\n")  # end es lo que se imprime al final de la línea, por defecto es un salto de línea

print("Hola", "mundo", end=" ")  # aquí el end es un espacio

# ahora trabajamos con ambos argumentos
print("Hola", "mundo", sep="-", end="!!!\n")  # aquí el sep es un guión y el end es tres signos de exclamación y un salto de línea

# Ahora trabajeremos con caracteres de escape y f-strings
#\n: Crea un salto de línea (como presionar Enter).
#\t: Crea una tabulación (espacio largo).
#\": Permite poner comillas dentro de un texto que ya usa comillas.
# Ejemplo de caracteres de escape
print("Hola\nmundo")  # aquí el \n crea un salto de línea
print("Hola\tmundo")  # aquí el \t crea una tabulación
print("Hola \"mundo\"")  # aquí el \" permite poner comillas dentro del texto

# Ahora trabajamos con f-strings
nombre = "Juan"
edad = 30
print(f"Hola, mi nombre es {nombre} y tengo {edad} años.")  # aquí usamos una f-string para imprimir el nombre y la edad
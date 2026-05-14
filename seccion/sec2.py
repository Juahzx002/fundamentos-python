# La seccion 2 sera para trbajar con cadenas
#Las cadenas en Python están rodeadas de comillas simples o comillas dobles.
#'Hola' es lo mismo que 'Hola'

print("Hola mundo.")  # aquí usamos comillas dobles
print('Hola mundo.')  # aquí usamos comillas simples

# Si queremos usar comillas dentro de una cadena, podemos usar el carácter de escape \ para evitar que se interpreten como el final de la cadena.
print("Ella dijo: \"Hola mundo.\"")  # aquí usamos comillas dobles y el carácter de escape \ para incluir comillas dentro de la cadena
print('Ella dijo: \'Hola mundo.\'')  # aquí usamos comillas simples y el carácter de escape \ para incluir comillas dentro de la cadena

# ahora veremos citas dentro de citas.
print("Ella dijo: 'Hola mundo.'")  # aquí usamos comillas dobles para rodear la cadena y comillas simples para la cita dentro de la cadena
print('Ella dijo: "Hola mundo."')  # aquí usamos comillas simples para rodear la cadena y comillas dobles para la cita dentro de la cadena

# tambien le podemos asignar una cadena a una variable
mensaje = "Hola mundo."
print(mensaje)  # aquí imprimimos la variable mensaje

# ahora  realizaremos una cadena multilinea usando comillas triples
mensaje_multilinea = """Hola mundo.
Este es un mensaje multilinea."""
print(mensaje_multilinea)  # aquí imprimimos la variable mensaje_multilinea
# ahora haremos una concatenación de cadenas usando el operador +
saludo = "Hola"
nombre = "Juan"
mensaje_concatenado = saludo + " " + nombre  # aquí concatenamos las cadenas usando el operador + y un espacio entre ellas.
print(mensaje_concatenado)  # aquí imprimimos la cadena concatenada, que es "Hola Juan".

# ahora haremos una repetición de cadenas usando el operador *
mensaje_repetido = saludo * 3  # aquí repetimos la cadena "Hola" tres veces usando el operador *.
print(mensaje_repetido)  # aquí imprimimos la cadena repetida, que es "HolaHolaHola".

# formato de cadenas
age = 30
txt = "my name is John, and I am " + age + " years old."  # aquí intentamos concatenar una cadena con un número, lo que genera un error porque no se pueden concatenar tipos diferentes.
print(txt)  # aquí intentamos imprimir la cadena, pero no se ejecutará debido al error anterior.
txt = "my name is John, and I am {} years old."  # aquí usamos un marcador de posición {} para indicar dónde queremos insertar el valor de la variable age.
print(txt.format(age))  # aquí usamos el método format() para insertar el valor de la variable age en el marcador de posición {}, lo que imprime "my name is John, and I am 30 years old.".

# las cadenas tambien son matrices de caracteres, por lo que podemos acceder a cada caracter individualmente usando su índice.
mensaje = "Hola mundo."
print(mensaje[0])  # aquí imprimimos el primer caracter de la cadena, que es 'H'
print(mensaje[1])  # aquí imprimimos el segundo caracter de la cadena, que es 'o'
print(mensaje[2])  # aquí imprimimos el tercer caracter de la cadena, que es 'l'

#bucles en cadenas
for x in mensaje:
    print(x)  # aquí imprimimos cada caracter de la cadena en una línea separada

# también podemos usar la función len() para obtener la longitud de una cadena
print(len(mensaje))  # aquí imprimimos la longitud de la cadena.

# tambien podemos comprobar si una frase esta presente en una cadena
ejemp = "Hola mundo, desde Python."
print("mundo" in ejemp)  # aquí comprobamos si la palabra "mundo" está presente en la cadena, lo que devuelve True.
print("adios" in ejemp)  # aquí comprobamos si la palabra "adios" está presente en la cadena, lo que devuelve False.

#ahora convertiremos la cadena en mayusculas y minusculas
print(mensaje.upper())  # aquí convertimos la cadena a mayúsculas
print(mensaje.lower())  # aquí convertimos la cadena a minúsculas

# ahora reemplazaremos una palabra en la cadena por otra
print(mensaje.replace("mundo", "Python"))  # aquí reemplazamos la palabra "mundo" por "Python" en la cadena

# ahora dividiremos la cadena en una lista de palabras usando el método split()
print(mensaje.split())  # aquí dividimos la cadena en una lista de palabras usando el espacio como separador.

# ahora uniremos una lista de palabras en una cadena usando el método join()
palabras = ["Hola", "mundo", "desde", "Python"]
print(" ".join(palabras))  # aquí unimos la lista de palabras en una cadena usando un espacio como separador.

# ahora usaremos el método strip() para eliminar los espacios en blanco al principio y al final de una cadena
mensaje_con_espacios = "   Hola mundo.   "
print(mensaje_con_espacios.strip())  # aquí eliminamos los espacios en blanco al principio y al final de la cadena.

# ahora usaremos el método find() para encontrar la posición de una palabra en una cadena
print(mensaje.find("mundo"))  # aquí encontramos la posición de la palabra "mundo" en la cadena, lo que devuelve 5.
print(mensaje.find("Python"))  # aquí intentamos encontrar la posición de la palabra "Python" en la cadena, lo que devuelve -1 porque no está presente.

# ahora usaremos el método count() para contar cuántas veces aparece una palabra en una cadena
print(mensaje.count("o"))  # aquí contamos cuántas veces aparece la letra "o" en la cadena, lo que devuelve 2.
print(mensaje.count("mundo"))  # aquí contamos cuántas veces aparece la palabra "mundo" en la cadena, lo que devuelve 1.

# ahora usaremos el método startswith() para comprobar si una cadena comienza con una palabra específica
print(mensaje.startswith("Hola"))  # aquí comprobamos si la cadena comienza con la palabra "Hola", lo que devuelve True.
print(mensaje.startswith("mundo"))  # aquí comprobamos si la cadena comienza con la palabra "mundo", lo que devuelve False.

# ahora usaremos el método endswith() para comprobar si una cadena termina con una palabra específica
print(mensaje.endswith("mundo."))  # aquí comprobamos si la cadena termina con la palabra "mundo.", lo que devuelve True.
print(mensaje.endswith("Hola"))  # aquí comprobamos si la cadena termina con la palabra "Hola", lo que devuelve False.

# ahora usaremos el método isalpha() para comprobar si una cadena contiene solo letras
print(mensaje.isalpha())  # aquí comprobamos si la cadena contiene solo letras, lo que devuelve False porque contiene espacios y un punto.
print("Hola".isalpha())  # aquí comprobamos si la cadena "Hola" contiene solo letras, lo que devuelve True.

# ahora usaremos el método isdigit() para comprobar si una cadena contiene solo dígitos
print(mensaje.isdigit())  # aquí comprobamos si la cadena contiene solo dígitos, lo que devuelve False porque contiene letras, espacios y un punto.
print("12345".isdigit())  # aquí comprobamos si la cadena "12345" contiene solo dígitos, lo que devuelve True.  

# ahora usaremos el método isspace() para comprobar si una cadena contiene solo espacios en blanco
print(mensaje.isspace())  # aquí comprobamos si la cadena contiene solo espacios en blanco, lo que devuelve False porque contiene letras y un punto.
print("   ".isspace())  # aquí comprobamos si la cadena "   " contiene solo espacios en blanco, lo que devuelve True.   

# ahora usaremos el método title() para convertir la primera letra de cada palabra en mayúscula
print(mensaje.title())  # aquí convertimos la primera letra de cada palabra en mayúscula, lo que devuelve "Hola Mundo.".

# ahora usaremos el método capitalize() para convertir la primera letra de la cadena en mayúscula
print(mensaje.capitalize())  # aquí convertimos la primera letra de la cadena en mayúscula, lo que devuelve "Hola mundo.".

# ahora usaremos el método swapcase() para convertir las letras mayúsculas en minúsculas y viceversa
print(mensaje.swapcase())  # aquí convertimos las letras mayúsculas en minúsculas y viceversa, lo que devuelve "hOLA MUNDO.".

# ahora usaremos el método zfill() para rellenar una cadena con ceros a la izquierda hasta alcanzar una longitud específica
print(mensaje.zfill(20))  # aquí rellenamos la cadena con ceros a la izquierda hasta alcanzar una longitud de 20 caracteres, lo que devuelve "0000000000Hola mundo.".   

# ahora usaremos el método lstrip() para eliminar los espacios en blanco al principio de una cadena
print(mensaje_con_espacios.lstrip())  # aquí eliminamos los espacios en blanco al principio de la cadena, lo que devuelve "Hola mundo.   ".

# ahora usaremos el método rstrip() para eliminar los espacios en blanco al final de una cadena
print(mensaje_con_espacios.rstrip())  # aquí eliminamos los espacios en blanco al final de la cadena, lo que devuelve "   Hola mundo.".

# ahora usaremos el método center() para centrar una cadena dentro de un espacio de una longitud específica
print(mensaje.center(20))  # aquí centramos la cadena dentro de un espacio de 20 caracteres, lo que devuelve "   Hola mundo.    ".

# ahora usaremos el método ljust() para alinear una cadena a la izquierda dentro de un espacio de una longitud específica
print(mensaje.ljust(20))  # aquí alineamos la cadena a la izquierda dentro de un espacio de 20 caracteres, lo que devuelve "Hola mundo.       ".

# ahora usaremos el método rjust() para alinear una cadena a la derecha dentro de un espacio de una longitud específica
print(mensaje.rjust(20))  # aquí alineamos la cadena a la derecha dentro de un espacio de 20 caracteres, lo que devuelve "       Hola mundo.".

# ahora usaremos el método partition() para dividir una cadena en tres partes: la parte antes del separador, el separador y la parte después del separador
print(mensaje.partition("mundo"))  # aquí dividimos la cadena en tres partes usando la palabra "mundo" como separador, lo que devuelve ('Hola ', 'mundo', '.'). 

# ahora usaremos el método rpartition() para dividir una cadena en tres partes: la parte antes del separador, el separador y la parte después del separador, pero buscando el separador desde el final de la cadena
print(mensaje.rpartition("o"))  # aquí dividimos la cadena en tres partes usando la letra "o" como separador, buscando desde el final de la cadena, lo que devuelve ('Hola mund', 'o', '.').    

# ahora usaremos el método splitlines() para dividir una cadena en una lista de líneas
mensaje_multilinea = """Hola mundo.
Este es un mensaje multilinea."""       
print(mensaje_multilinea.splitlines())  # aquí dividimos la cadena multilinea en una lista de líneas, lo que devuelve ['Hola mundo.', 'Este es un mensaje multilinea.'].

# ahora usaremos el método expandtabs() para reemplazar las tabulaciones en una cadena por espacios
mensaje_con_tabs = "Hola\tmundo.\tEste es un mensaje con tabulaciones."
print(mensaje_con_tabs.expandtabs(4))  # aquí reemplazamos las tabulaciones en la cadena por espacios, usando una tabulación de 4 espacios, lo que devuelve "Hola    mundo.    Este es un mensaje con tabulaciones.".   

# ahora usaremos el método islower() para comprobar si todas las letras de una cadena están en minúscula
print(mensaje.islower())  # aquí comprobamos si todas las letras de la cadena están en minúscula, lo que devuelve False porque contiene letras mayúsculas.
print("hola mundo.".islower())  # aquí comprobamos si todas las letras de la cadena "hola mundo." están en minúscula, lo que devuelve True.

# ahora usaremos el método isupper() para comprobar si todas las letras de una cadena están en mayúscula
print(mensaje.isupper())  # aquí comprobamos si todas las letras de la cadena están en mayúscula, lo que devuelve False porque contiene letras minúsculas.
print("HOLA MUNDO.".isupper())  # aquí comprobamos si todas las letras de la cadena "HOLA MUNDO." están en mayúscula, lo que devuelve True. 

# ahora usaremos el método isalnum() para comprobar si una cadena contiene solo letras y números
print(mensaje.isalnum())  # aquí comprobamos si la cadena contiene solo letras y números, lo que devuelve False porque contiene espacios y un punto.
print("HolaMundo123".isalnum())  # aquí comprobamos si la cadena "HolaMundo123" contiene solo letras y números, lo que devuelve True.

# ahora usaremos el método isdecimal() para comprobar si una cadena contiene solo caracteres decimales
print(mensaje.isdecimal())  # aquí comprobamos si la cadena contiene solo caracteres decimales, lo que devuelve False porque contiene letras, espacios y un punto.
print("12345".isdecimal())  # aquí comprobamos si la cadena "12345" contiene solo caracteres decimales, lo que devuelve True.

# ahora usaremos el método isidentifier() para comprobar si una cadena es un identificador válido en Python
print(mensaje.isidentifier())  # aquí comprobamos si la cadena es un identificador válido en Python, lo que devuelve False porque contiene espacios y un punto.
print("HolaMundo".isidentifier())  # aquí comprobamos si la cadena "Hola Mundo" es un identificador válido en Python, lo que devuelve True.  


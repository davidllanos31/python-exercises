
# Programa sencillo para saber si un número es palíndromo
# Un número palíndromo se lee igual de izquierda a derecha que de derecha a izquierda

# Pedimos al usuario que ingrese un número
numero = input("Ingresa un número: ")

# Convertimos el número a texto para poder invertirlo
texto = str(numero)

# Invertimos el texto usando [::-1]
texto_invertido = texto[::-1]

# Comparamos el texto original con el invertido
if texto == texto_invertido:
    print("Es palíndromo")
else:
    print("No es palíndromo")

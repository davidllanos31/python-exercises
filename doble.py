# Ejercicio 2: Doble de un número
# Pide al usuario un número y muestra su doble

# Escribe tu código aquí

# numero = input("ingrese un numero:")
# numero = int(numero)
# print("el doble del numero es " + str(numero * 2))

entrada = int(input("Ingresa un número: "))
try: 
    print("El doble es:", entrada * 2)
except ValueError:
    print("Ingresa solo números, no letras")
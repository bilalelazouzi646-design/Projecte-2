# Exercici 4: casting (canviar el tipus d'una variable)

# float() converteix el que escrivim en un número amb decimals
numero1 = float(input("Introdueix el primer número decimal: "))
numero2 = float(input("Introdueix el segon número decimal: "))

suma = numero1 + numero2

# int() treu els decimals. No arrodoneix, només els talla
suma_entera = int(suma)

print("La suma és:", suma)
print("Convertit a enter:", suma_entera)

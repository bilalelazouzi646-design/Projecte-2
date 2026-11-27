# Condicional 3: saber si un número és positiu, negatiu o zero

numero = float(input("Introdueix un número: "))

if numero > 0:
    print("El número és positiu.")
elif numero < 0:
    print("El número és negatiu.")
else:
    # Si no és més gran ni més petit que 0, és el 0
    print("El número és zero.")

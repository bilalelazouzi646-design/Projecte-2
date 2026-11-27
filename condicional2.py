# Condicional 2: dir quin és el més gran de tres números

numero1 = float(input("Introdueix el primer número: "))
numero2 = float(input("Introdueix el segon número: "))
numero3 = float(input("Introdueix el tercer número: "))

# Mirem si el primer és més gran que els altres dos
if numero1 >= numero2 and numero1 >= numero3:
    print("El major és:", numero1)
# Si no, mirem si ho és el segon
elif numero2 >= numero1 and numero2 >= numero3:
    print("El major és:", numero2)
# Si no és cap dels dos, mostrem el tercer
else:
    print("El major és:", numero3)

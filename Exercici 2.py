# Exercici 2: operacions amb dos números enters

numero1 = int(input("Introdueix el primer número: "))
numero2 = int(input("Introdueix el segon número: "))

# Fem les operacions bàsiques i les mostrem
print("Suma:", numero1 + numero2)
print("Resta:", numero1 - numero2)
print("Multiplicació:", numero1 * numero2)

# Abans de dividir mirem que el segon número no sigui 0,
# perquè dividir entre 0 dona error
if numero2 != 0:
    print("Divisió:", numero1 / numero2)
else:
    print("No es pot dividir entre 0")

# Mostra tots els números parells de l'1 al 200

# range(1, 201) va de l'1 fins al 200 (el 201 no hi entra)
for numero in range(1, 201):
    # Si en dividir entre 2 el residu és 0, el número és parell
    if numero % 2 == 0:
        print(numero)

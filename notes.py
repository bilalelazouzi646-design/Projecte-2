# Demanem notes fins que l'usuari escrigui -1
# i al final diem si alguna de les notes era un 10

# Al principi encara no hem vist cap 10
hi_ha_deu = False

# Demanem la primera nota abans d'entrar al bucle
nota = float(input("Introdueix una nota (-1 per acabar): "))

# El bucle es repeteix mentre la nota no sigui -1
while nota != -1:
    if nota == 10:
        hi_ha_deu = True
    # Demanem la nota següent
    nota = float(input("Introdueix una nota (-1 per acabar): "))

# Quan surt del bucle, mirem si hem trobat algun 10
if hi_ha_deu:
    print("Hi ha hagut alguna nota que té un 10")
else:
    print("No hi ha cap 10")

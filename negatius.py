# Demanem 10 números i al final diem si algun era negatiu

# Al principi encara no hem vist cap negatiu
hi_ha_negatiu = False

# El for es repeteix 10 vegades
for vegada in range(10):
    numero = float(input("Introdueix un número: "))
    if numero < 0:
        hi_ha_negatiu = True

if hi_ha_negatiu:
    print("Hi havia almenys un nombre negatiu")
else:
    print("No hi ha cap nombre negatiu")

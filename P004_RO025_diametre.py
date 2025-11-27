#P004_RO025_diametre.py

#Se tiene un recipiente cilíndrico con capacidad en litros.
#Su altura es un dato en metros.
#Determine el diámetro de la base

from math import *

pi = 3.1416
h = int(input("valor de h en m ="))
h = h * 10 
v = int(input("valor de v = "))

#v = (pi * r**2 * h)
r = sqrt (v / pi * h)
d = r * 2

print ("r = ")
print ("d = ")

#a = ((pi * r**2)*2) + (pi * r * 2 * h)
#d = round((a - 2 + pi * r**2) / (pi * h), 3)
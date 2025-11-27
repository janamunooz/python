#P011_RO032_diagonals.py

from math import *

altura = float(input("altura del bloc ="))
base = float(input("base del bloc ="))
amplada = float(input("amplada del bloc ="))

#cara 1 = perfil
#cara 2 = planta
#cara 3 = alçat

diagonal_perfil = sqrt(base**2 + altura**2)
diagonal_planta = sqrt(base**2 + amplada**2)
diagonal_alcat = sqrt(amplada**2 + altura**2)

print("diagonal perfil (cara 1) = ", diagonal_perfil)
print("diagonal planta (cara 2) = ", diagonal_planta)
print("diagonal alcat (cara 3) = ", diagonal_alcat)

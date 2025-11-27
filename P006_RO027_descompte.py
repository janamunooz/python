#P006_RO027_descompte.py

from math import *

preu = float(input("preu = "))
nombre_articles = float(input("nombre d'articles= "))

if nombre_articles > 4:
    preu = 0.9 * preu
total = nombre_articles * preu
print("total = ", total)
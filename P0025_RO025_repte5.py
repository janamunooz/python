#P0025_RO025_repte5.py
#Resultats dels reptes d'una matèria

from math import *

repte = int(input("valor de repte ="))
#70% sobre 100
unitats = int(input("valor d'unitats = "))
#20% sobre 10
tasca1 = int(input("valor de tasca 1 = "))
tasca2 = int(input("valor de tasca 2 = "))
tasca3 = int(input("valor de tasca 3= "))
#10% sobre 10

#nota repte = nr
nr = repte * 0.7

#nota unitats = nu
nu = unitats * 10 * 0.2

#nota tasques = nt
nt = ((tasca1 + tasca2 + tasca3)/3) * 10 * 0.10

#nota final = nf
nf = nr + nu + nt

print("nota final de la matèria sobre 100 =", nf)

#P012_RO032_calificacio.py

from math import *

nota1 = float(input("nota 1 = "))
nota2 = float(input("nota 2 = "))
nota3 = float(input("nota 3 = "))

if nota2 < nota1 > nota3 :
    print("La nota més alta és la nota 1, de valor = ", nota1)
    
if nota1 < nota3 > nota2:
     print("La nota més alta és la nota 3, de valor = ", nota3)
     
if nota1 < nota2 > nota3:
    print("La nota més alta és la nota 2, de valor = ", nota2)
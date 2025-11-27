#P007_RO030_sou-obrer.py

hores = float(input("hores treballades = "))
preu_hora = float(input("preu per hora = "))
reduccions = float(input("reduccions = "))

if hores == 40:
    sou_setmana = (preu_hora * hores) - reduccions

else:
    sou_setmana = (preu_hora * 40) - * 1.5 * (hores - 40) - reduccions
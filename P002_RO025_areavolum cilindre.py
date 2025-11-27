# P002_RO025_areavolum cilindre.py

pi = 3.1416
h = int(input("valor de h = "))
r = int(input("valor de r = "))

print ("Àrea i volum d'un cilindre. Dades en cm")
#volum = pi * pow(radi,2) * h
#volum = pi * r * r * h
volum = round((pi * r**2 * h),3)
area = round(((pi * r**2)*2) + (2 * pi * r * h), 3)

print ("volum = ", volum, "cm3")
print ("area = ", area, "cm2")
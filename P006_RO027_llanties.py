#P006_RO027_llanties.py

llanties = int(input("nombre de llanties a comprar ="))
punitat = int(input("preu inicial d'una llantia ="))

if llanties > 4:
    punitat = punitat * 0.9
    
ppagat = llanties * punitat

print("preu pagat per les llanties =", ppagat)
#P026_RO071_exercici3

#c = int(input("cost mensual = "))
x = int(input("quantitat d'articles = "))

ingres = 2.4 * x
cost_produccio = 50 + 2 * x
ganancies = ingres - cost_produccio

print("l'ingrés d'aquest mes ha estat de", ingres, "euros")
print("el cost de producció de ", x, "atricles ha estat de", cost_produccio, "euros")
print("les ganancies d'aquest mes són de", ganancies , "euros")

#print("per que els costos igualin els ingressos:")
if ingres == cost_produccio:
    print("per que els costos igualin els ingressos:")
    print("el nombre d'articles venuts és de 125")
    
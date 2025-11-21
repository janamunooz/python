#A1_partit_voleibol.py

#inicialitzem variables
persones_camp = 6 #persones jugant dins del camp
pilota = int(input("posició a la que la pilota va = "))
pilota_curta = int(input("la pilota va curta? ")) #1 = si, 0 = no
meva_posició = 5 #el voleibol s'organitza en posicions de la 1 a la 6, en aquest cas, la meva és la 5.

print("saca la jugadora de l'altre equip, al nostre camp estem en posició de recepció")

if pilota_curta == 1:
    print("la pilota va curta")
    
else:
    print("la pilota va llarga")

for i in range (1, 7):
    print ("comprovem si la pilota va a la posició ", i)
    
print("la pilota ve cap al nostre camp, a la posició ", pilota)
    
if pilota == meva_posició and pilota_curta == 1:
    print("donar una passa ràpidament endavant i passar la pilota a la companya a posició 3")
    
elif pilota == meva_posició and pilota_curta == 0:
    print("donar una passa ràpidament enrrere i passar la pilota a la companya a posició 3")
    
else: #la pilota ha arribat a una altra companya
    print("la pilota no ve a mi, estar atenta a la pilota per si retorna a la meva posició")
    
print("hem de passar la bola a l'altre camp, per tant:") #comprovem qui és la jugadora més dèbil de l'altre equip

for i in range (1, 7):
    print("comprovem si la jugadora a la posició ", i, " és bona o no")
    
print("es passa la bola a l'altre camp a la jugadora més dèbil i fem punt")
print("    partit guanyat!!")
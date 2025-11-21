#A1_truita_patates.py

#inicialitzar variables
num_persones = 4
ambCeba = 0
num_ous = 0
num_patates = 0
num_cebes = 0

num_patates = num_persones + 1 #una patata per persona + una extra
num_ous = num_persones + 2 #un ou per persona + 2 extres

print("per fer una truita per ", num_persones, "necessitem:")
print(" ", num_ous, "ous")
print(" ", num_patates, "patates")

if ambCeba == True:
    num_cebes = 1
    
print("comencem a cuinar!!")

#pelar i tallar les patates
for i in range (1, num_patates):
    print("pelem i rentem la patata ", i)
#fregim les patates
    
print("en una paella, aboquem suficient oli per a cobrir les patates")
print("quan l'oli estigui calent, afegim les patates")
print("mentre cuinem les patates, trenquem i batim els ous")

for i in range (1, num_ous):
    print("trenquem i posem al bol l'ou ", i)
    
#batim els ous
print("batre els ous")
#treure les patates de la paella
print("quan estiguin llestes, treiem les patates de la paella i escorrim l'oli")
#si hi posem ceba, l'hem de preparar
if ambCeba == True:
    print("tallem la ceba, la cuinem i quan estigui daurada la posem a la barreja")
    
#cuinem la truita
print("aboquem la barreja a la paella")
print("   - la cuinem durant 5 minuts")
print("   - amb compte, li donem la volta")
print("   - la cuinem durant 5 minuts més")

print("la teva truita està llesta per menjar!")

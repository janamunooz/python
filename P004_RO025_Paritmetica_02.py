#P004_RO025_Paritmetica_02.py


a1 = int(input("valor d'a1 = "))
n = int(input("valor de n = "))
d = int(input("valor de d = "))

while n <= 32:
    an = a1 + (n-1) * d
    #print ("a", n-1, "= ", round(an,2))
    print (d, a1, end = " ")
    n = n + 1
#print ("a", n-1, "= " round(an,2))
print (d, a1, end = " ")
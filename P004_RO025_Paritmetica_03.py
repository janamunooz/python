#P004_RO025_Paritmetica_03.py

"""
comentaris llargs amb tres cometes
"""

a1 = -203
an = 902.5 #terme enèssim
d = 16.5

#a = a1 + (n - 1) * d
n = ((an - a1) / d) + 1
print ("n = ", n)
print () #deixa una linea abaix per visualitzar bé

k = n

n = 1
s = 0
print ("n          a              s         \n")

while n < k+1:
    a = a1 + (n - 1) * d
    s = a + s #variable afegida
    print(n, "       ",a,"        ",      s)
    #print(s, end = " ")
    n = n + 1
#P020_RO041_exemple2.py

a = int(input("valor d'a = "))
b = int(input("valor de b = "))
c = int(input("valor de c = "))
t = 0

if a < b or c <= b:
    t = a + b
else:
    t = b - c
    
print("a = ", a, "   t = ", t)
print("b = ", b, "   t = ", t)
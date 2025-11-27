#P004_RO025_Paritmetica_04.py

print("Menú progressió aritmètica     ")
print("-----------------------------------\n")
print("Prem l'opció de càlcul:      \n")
print("Opció 1: darrer terme an ")
print("Opció 2: primer terme a1")
print("Opció 3: nombre de termes n")
print("Opció 4: diferencia o raó d")
opcio = int(input("prem l'opció entre 1 i 4"))

if opcio == 1:
    a1 = eval(input("a1 = "))
    n = int(input("n = "))
    d = eval (input("d = "))
    
    iteracions = n
    n = 1
    while n <= iteracions:
        an = a1 + (n-1) * d
        print(round(an,2),end = " ")
        n = n + 1
    
    
if opcio ==2:
    an = eval(input("an = "))
    n = int(input("n = "))
    d = eval (input("d = "))
    
    iteracions = n
    n = 1
    while n <= iteracions:
        a1 = an - (n-1) * d
        print(round(a1,2),end = " ")
        n = n + 1

if opcio ==3:
    an = eval(input("an = "))
    a1 = eval(input("a1 = "))
    d = eval(input("d = "))
    
    n = ((an-a1)/d) + 1
    
    if n == int(n): #if n is integer
        print("n = ", int(n))
    else:
        print("El nombre de termes ha de ser sencer")

if opcio ==4:
    pass
#P003_RO024_fibonacci.py
#1, 1, 2, 3, 5, 8, 13... fins a 100

anterior = 0
fibonacci = 1
maxim = 100

print ("Sèrie de Fibonacci dels ", maxim , "primers nombres/n")
print (0, fibonacci, end = " ") #per que es posi al costat

while fibonacci < maxim:
    x = fibonacci #x = variable intermitja
    fibonacci = fibonacci + anterior
    anterior = x
    print (fibonacci, end = " ")
    
anterior = 0
fibonacci = 1
maxim = 100
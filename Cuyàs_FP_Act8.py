import random
import math

#Tarea 1: lanzamiento de dados y suma de ambos
dado1 = random.randint(1, 6)
dado2 = random.randint(1, 6)
total = dado1 + dado2

print("Dado 1: ",dado1, "\nDado 2: ",dado2, "\nEl total es: ", total)

#Tarea 2: cálculo de hipotenusa de un triángulo rectángulo
cateto1 = float(input("Introduce el valor del primer cateto: "))
cateto2 = float(input("Introduce el valor del segundo cateto: "))
hipotenusa = math.sqrt(cateto1**2 + cateto2**2)

print("La hipotenusa del triángulo rectángulo es: ", hipotenusa)

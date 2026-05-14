#crear un programa que muestre si el numero es positivo,negativo o
#neutro. si es poitivo que multiplique el numero ingresado por 5
print("Programa positivo negativo o neutro")
n=int(input("ingrese un numero\n"))
r=n*5
if n >0:
  print("El resutado multiplicado por 5 es :",r)
elif n <0:
    print("El numero es negativo",n)
else:
    print("el numero es neutro")

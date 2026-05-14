#una discoteca permite el ingreso solo a personas mayores de edad
#si la persona tiene 18 años o mas se verifica si es
print("programa discoteca")
edad=int(input("ingrese su edad\n"))
vip=str(input("es cliente vip si/no \n"))

if vip == "si" and edad >= 18:
    print("entra gratis")
elif vip == "no" and edad <= 18:
    print("debe pagar su entrada ")
else:
    print("acceso negado")

#EST.SEQ_LT01.05.
#Declaracao de variaveis.
a: int=0
b: int=0
c: int=0

#Inicio.
a= int(input("Atribua o valor de A: "))
b= int(input("Atribua o valor de B: "))
c= int(input("Atribua o valor de C: "))
delta= ((b**2)-4*a*c)
print("O valor do delta: ",delta)
if delta >0:
    print("Continue o calculo")
else:
    print("Recomece o calculo")
raiz1= ((-(-b)+(delta**0.5))/2*a)
print("x` = ",raiz1)
raiz2= ((-(-b)-(delta**0.5))/2*a)
print("x`` = ",raiz2)
#Fim.
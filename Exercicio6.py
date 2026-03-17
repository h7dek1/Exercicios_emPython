#EST.SEQ_LT01.06.
#Declaracao de variaveis.
x: int=0
y: int=0

#Inicio.
x= int(input("Atribua o valor de x: "))
y= int(input("Atribua o valor de y: "))
if x>=0:
    print("Atribua um novo valor a x ")
    x= int(input("Novo valor de x:"))
else:
    print("Mantenha o valor de x")
if y>=0:
    print("Atribua um novo valor a y: ")
    y= int(input("Novo valor de y:"))
else:
    print("Mantenha o valor de y: ")
print("Os valores de x e y sao respectivamente: ",x,y)
#Fim.
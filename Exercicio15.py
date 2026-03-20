#EST.SEQ_LT01.15.
#Declaracao de variaveis.
cat1: int=0
cat2: int=0

#inicio
cat1= int(input("Atribua o valor do 1° cateto: "))
cat2= int(input("Atribua o valor do 2° cateto: "))
hip=((cat1**2+cat2**2)**0.5)
print("O valor da hipotenusa é: ",hip)
#fim
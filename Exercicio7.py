#EST.SEQ_LT01.07.
#Declaracao de variaveis.
comprimento: int=0
largura: int=0
altura: int=0

#Inicio.
comprimento= int(input("Atribua o valor do comprimento: "))
largura= int(input("Atribua o valor do largura: "))
altura= int(input("Atribua o valor do altura: "))
volume= (comprimento*largura*altura)
print("O volume do paralelepipedo: ",volume)
#Fim.
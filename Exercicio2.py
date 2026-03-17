#EST.SEQ_LT01.02.
#Declaração de variaveis.
salario: int=0
novo_salario: int=0

#Inicio.
salario= int(input("Digite o valor do salario:"))
novo_salario= (salario + ((15/100)*salario))
print("seu novo salario com reajuste de 15% é:", novo_salario)
#Fim.
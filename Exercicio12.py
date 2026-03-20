#EST.SEQ_LT01.12
#Declaracao de variaveis
a_atual: int=0
a_nasc: int=0

#Inicio.
a_atual= int(input("Defina o ano atual: "))
a_nasc= int(input("Defina o ano de nascimento: "))
idade= (a_atual-a_nasc)
idade_f= (idade+17)
print("Sua idade atual: ",idade)
print("Sua idade daqui 17: ",idade_f)
#Fim.
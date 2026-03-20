#EST.SEQ_LT01.16
#Declaracao de variaveis.
h_trab: int=0
v_hora: int=0
perc_desc: int=0
n_depend: int=0

#Inicio.
h_trab= int(input("Horas trabalhadas: "))
v_hora= int(input("Valor da hora trabalhada: "))
perc_desc= int(input("Percentual de desconto: "))
n_depend= int(input("Número de dependentes: "))
salario_b= (h_trab*v_hora)
salario_l= (salario_b - ((perc_desc/100)*salario_b))
salario_f = (salario_l - (n_depend*100))
print("O sálario final a receber é: ",salario_f)
#Fim.
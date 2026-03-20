#EST.SEQ_LT01.17.
#Declaracao de variaveis.
tempo_p: int=0
v_media: int=0

#Início.
tempo_p= int(input("O tempo de percurso em minutos: "))
v_media= int(input("Velocidade média: "))
dist_perc= ((v_media*tempo_p)/60)
litros_g= (dist_perc/12)
print("A distância do percurso foi de: ",dist_perc)
print("A quantidade de litros gastos foi de: ",litros_g)
#Fim.
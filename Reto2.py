#Realizar una funcion que reciba días, horas, minutos y segundos
#como lista y retorne su resultado en milisegundos. 

def militime(day=0, hour=0, minute =0, second=0):
    final_time = 0
    hour += day*24
    minute += hour*60
    second += minute*60
    final_time += second*1000
    print(final_time)

militime(2,50,24,12)
from Menu import *

#votos_partidos = [0,0,0,0,0]
votos_partidos = [888,555,333,1850,999,777,1400,180,2500,60]

finalizar=False

while finalizar!=True:
    cargar_total(votos_partidos)
    print("¡Bienvenido/a! ¿Que quisiera hacer?")
    print("1) Cargar votos nuevos")
    print("2) Ver votos cargados")
    print("3) Ver partidos con menos del 10% de los votos")
    print("4) Ver partidos con menos del 15% de los votos")
    print("5) Ver partidos con menos del 20% de los votos")
    print("6) Ver partidos con mas de 500 votos") 
    print("7) Ver partidos con mas de 1000 votos") 
    print("8) Ver partidos mayores al promedio") 
    print("9) Ver partido con menos votos") 
    print("10) Ver si se necesita segunda vuelta")
    print("11) Finalizar")
    finalizar = elegir_opcion(input("¿Que operación quisiera realizar? :  "),votos_partidos,len(votos_partidos))
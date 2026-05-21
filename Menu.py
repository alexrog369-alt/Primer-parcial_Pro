from Prints import *
from Funciones import *
from Inputs import *

def elegir_opcion(opcion,lista,partidos):
    match opcion:
        case "1":
                cargar_votos(lista,total,partidos)
        case "2":
            if comprobar_carga_cero(total)==False:
                mostrar_pantallazo(lista,total)
        case "3":
            if comprobar_carga_cero(total)==False:
                mostrar_porcentaje(lista,total,10)
        case "4":
            if comprobar_carga_cero(total)==False:
                mostrar_porcentaje(lista,total,15)
        case "5":
            if comprobar_carga_cero(total)==False:
                mostrar_porcentaje(lista,total,20)
        case "6":
             if comprobar_carga_cero(total)==False:
                mostrar_mayores_a_valor(lista,total,500)
        case "7":
            if comprobar_carga_cero(total)==False:
                ordenar_votos_descendente(lista)
        case "8":
            if comprobar_carga_cero(total)==False:
                mostrar_mayores_a_promedio(lista,total)
        case "9":
            if comprobar_carga_cero(total)==False:
                mostrar_menos_votado(lista,total)
        case "10":
            if comprobar_carga_cero(total)==False:
                comprobar_segunda_vuelta(lista,total)
        case "11":
            print("-"*46,"\n¡Gracias por usar el programa!\n",46*"-")
            return True
        case _:
            print("-"*46,"\nDato erroneo\n",46*"-")            
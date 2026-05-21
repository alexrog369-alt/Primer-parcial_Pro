from Funciones import *

def cargar_votos(lista, total, partidos):
    print("-"*46)
    suma_total = 0
    for i in range(partidos):
        while True:
            pregunta = identificar_entero_positivo(input(f"Ingrese la cantidad de votos del partido {i+1}: "))
            if pregunta == "error":
                print("-"*46, "\nDato ingresado incorrectamente. Intente de nuevo\n",46*"-")
            else:
                lista[i] = pregunta
                suma_total += pregunta
                break
    print("-"*46, "\nCarga correcta\n",46*"-")
    total[0] = suma_total
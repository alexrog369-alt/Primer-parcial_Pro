total=[0]

def cargar_total(partidos):
    suma_total = 0
    for i in range(len(partidos)):
            suma_total += partidos[i]
    total[0] = suma_total

def comprobar_carga_cero(total):
    if total == [0]:
        print("-"*46,"\nTodavía no se han cargado datos al sistema\n",46*"-")
        return True
    else:
        return False
    
def promediar(sumatoria,partidos):
    promedio = round(sumatoria/partidos,2)
    return promedio

def identificar_entero_positivo(num):
    info_temporal = 0
    for i in num:
        if (ord(i)>57) or (ord(i)<48):
            return "error"
        else:
            info_temporal += int(i)
    if info_temporal !=0:
        return int(num)
    else:
        return "error"

def porcentual(chico,total):
    return round(chico/total*100,2)

def ordenar_votos_descendente(lista_votos):
    partidos = []
    for i in range(len(lista_votos)):
        partidos.append(i + 1)
    
    n = len(lista_votos)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista_votos[j] < lista_votos[j + 1]:

                lista_votos[j], lista_votos[j + 1] = lista_votos[j + 1], lista_votos[j]
                
                partidos[j], partidos[j + 1] = partidos[j + 1], partidos[j]
    
    print("\nPartidos ordenados por votos (Descendente):")
    for i in range(len(lista_votos)):
        print(f"Partido {partidos[i]}: {lista_votos[i]} votos")
def mostrar_menu():
    """
    Menu principal con las 12 opciones del sistema de elecciones.
    """
    print("\n" + "="*50)
    print("\n--- SISTEMA DE ELECCIONES ---")
    print("1. Cargar votos (5 partidos)")
    print("2. Mostrar total de votos por partido")
    print("3. Declarar partido con mayoria de votos")
    print("4. Declarar partido con menor cantidad de votos")
    print("5. Encontrar partido con un porcentaje especifico")
    print("6. Calcular el porcentaje de votos en blanco")
    print("7. Ordenar partidos por cantidad de votos (Descendente)")
    print("8. Mostrar el segundo partido más votado")
    print("9. Mostrar partidos con menos del 15% de votos")
    print("10. Buscar un partido especifico por votos")
    print("11. Hardcodear datos (Carga automática de prueba)")
    print("12. Salir del programa")
    print("="*50)


from Funciones import *

def imprimir_datos_partido(num,votos,total):
    return print(f"Partido {num}: {votos} votos ( {porcentual(votos,total)} % )")

def mostrar_pantallazo(lista,total):
    print("-"*46)
    contador = 0
    for i in range(len(lista)):
        contador += 1
        imprimir_datos_partido(i+1,lista[i],total[0])
    print(f"Hay {contador} partidos, que suman {total[0]} de votos\n",46*"-")

def mostrar_porcentaje(lista,total,porcentaje):
    print("-"*46)
    contador = 0
    for i in range(len(lista)):
        if lista[i] < (total[0]/(100/porcentaje)):
            contador+=lista[i]
            imprimir_datos_partido(i+1,lista[i],total[0])
    if contador==0:
        print("No hay datos que coincidan con lo solicitado")
    else:
        print(f"Los partidos con menos del {porcentaje}% suman:")
        print(f"{porcentual(contador,total[0])}% del total votado\n",46*"-")

def mostrar_mayores_a_valor(lista,total,limite):
    print("-"*46)
    contador_votos = 0
    contador_partidos = 0
    for i in range(len(lista)):
        if lista[i] > limite:
            contador_votos+=lista[i]
            contador_partidos+=1
            imprimir_datos_partido(i+1,lista[i],total[0])
    if contador_partidos==0:
        print("No hay datos que coincidan con lo solicitado")
    else:
        print(f"Los partidos con mas de {limite} votos son {contador_partidos}.")
        print(f"Suman {contador_votos} votos.")
        print(f"Promedian {promediar(contador_votos,contador_partidos)} c/u\n",46*"-")

def mostrar_mayores_a_promedio(lista,total):
    print("-"*46)
    contador_votos = 0
    contador_partidos = 0
    promedio = promediar(total[0],len(lista))
    for i in range(len(lista)):
        if lista[i] > (promedio):
            contador_votos+=lista[i]
            contador_partidos+=1
            imprimir_datos_partido(i+1,lista[i],total[0])
    if contador_partidos==0:
        print("No hay datos que coincidan con lo solicitado")
    else:
        print(f"Los partidos que superan el promedio ({promedio} votos) son {contador_partidos}.")
        print(f"Sus votos suman el {porcentual(contador_votos,total[0])}% del total votado\n",46*"-")

def mostrar_menos_votado(lista,total):
    print("-"*46)
    dato_temporal = total[0]
    rastreo = 0
    for i in range(len(lista)):
        if lista[i] < dato_temporal:
            dato_temporal=lista[i]
            rastreo=i
        elif lista[i] == dato_temporal:
            return print("Hay más de un partido dentro de los menos votados\n",46*"-")
    print(f"El partido menos votado es el {rastreo+1}.")
    print(f"Tiene {lista[rastreo]} votos ( {porcentual(dato_temporal,total[0])}% )\n",46*"-")

def comprobar_segunda_vuelta(lista,total):
    print("-"*46)
    guarda_votos = 0
    guarda_orden = 0
    for i in range(len(lista)):
        if lista[i] > (total[0]/2):
            if lista[i] > (guarda_votos):
                guarda_votos=lista[i]
                guarda_orden = i
            elif lista[i] == (guarda_votos):
                return print("Hay más de un partido ganador. Debe realizarse la segunda vuelta\n",46*"-")
    if guarda_votos==0:
        print("No hay partido que supere el 50%. Debe realizarse la segunda vuelta\n",46*"-")
    else:
        print(f"¡El partido ganador es el {guarda_orden}!")
        print(f"Tiene {guarda_votos} ( {porcentual(guarda_votos,total[0])}% )\n",46*"-")
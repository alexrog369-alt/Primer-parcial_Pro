lista_nombres = ["Partido C++","Delante con Unity","Juntos con Godot","Steam por Siempre","Todos con Java"]

def ordenar_bubble(lista,ascendente):
    for i in range (len(lista)-1):
        swap = False
        for j in range (len(lista) - i - 1):
            if ascendente == True:
                if lista[j]>lista[j+1]:
                    aux = lista[j]
                    lista[j] = lista[j+1]
                    lista[j+1] = aux
                    swap = True
            else:
                if lista[j]<lista[j+1]:
                    aux = lista[j]
                    lista[j] = lista[j+1]
                    lista[j+1] = aux
                    swap = True
        if swap == False:
            break
    return lista

print(ordenar_bubble(lista_nombres,True))
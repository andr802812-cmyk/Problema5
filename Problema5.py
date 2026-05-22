#funcion para calcular el total de horas trabajadas por cada recurso
def totalhrs (horas):
    total = 0

    for horas in horas:
        total += horas
    return total
#funcion para determinar si el recurso esta en sobretiempo o en horario estandar
def jornada(horas):
    total = totalhrs(horas)
    if total > 40:
        return "Sobretiempo"
    else:
        return "Horario estandar"
#lista de recursos con sus horas trabajadas en la semana    

recursos =[ 
    ["Laura", 7, 8, 6, 5, 4],
    ["Carlos", 8, 8, 8, 8, 8],
    ["Ana", 6, 6, 6, 6, 6],
    ["Pedro", 9, 9, 9, 9, 9]
]
#imprimir el resultado para cada recurso

for recurso in recursos:
    nombre = recurso[0]
    horas = recurso[1:]
    total = totalhrs(horas)
    resultado = jornada(horas)
    print(f"{nombre}: {total} horas, jornada en {resultado}")


    
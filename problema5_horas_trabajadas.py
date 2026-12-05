
# Matriz con los trabajadores y las horas laboradas
# de lunes a viernes

trabajadores = [
    ["Carlos", 9, 9, 8, 9, 8],
    ["Ana", 8, 8, 8, 8, 8],
    ["Laura", 7, 8, 8, 8, 7],
    ["Miguel", 10, 9, 9, 8, 8]
]
  
# Funcion para calcular las horas semanales
def calcular_jornada(recurso):
    total_horas = sum(recurso[1:])

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total_horas, clasificacion

# Recorrer la matriz y mostrar los resultados
print("INFORME DE HORAS TRABAJADAS EN LA SEMANA")
print("----------------------------------------")

for recurso in trabajadores:
    total, jornada = calcular_jornada(recurso)

    print("Trabajador:", recurso[0])
    print("Total de horas:", total)
    print("Clasificacion:", jornada)
    print("----------------------------------------")

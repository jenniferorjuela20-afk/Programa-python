horas_trabajadas = [
    ["Juan", 8, 8, 8, 8, 8],
    ["Maria", 8, 8, 8, 8, 6],
    ["Carlos", 9, 9, 9, 9, 8],
    ["Laura", 7, 8, 8, 8, 7]
]
def calcular_horas(matriz):
    for recurso in matriz:
        nombre = recurso[0]
        total_horas = sum(recurso[1:6])
        if total_horas>40: 
            clasificacion = "Sobretiempo"
        else:
            clasificacion = "Horario estándar"
        print("Nombre:", nombre)
        print("Total de horas semanales:", total_horas)
        print("Clasificación:", clasificacion)
calcular_horas(horas_trabajadas)

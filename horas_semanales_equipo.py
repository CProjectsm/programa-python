# Fase 5 - Evaluación Final POA
# Curso: Fundamentos de Programación (213022)
# Problema 5: Cálculo y clasificación de horas semanales de trabajo

def calcular_horas_y_clasificar(horas_dias):
    """Calcula la suma total de horas semanales y clasifica la jornada laboral."""
    total_horas = 0
    for horas in horas_dias:
        total_horas += horas
    
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
        
    return total_horas, clasificacion

def procesar_equipo(matriz_recursos):
    """Recorre la matriz de recursos y muestra el total de horas y su clasificación."""
    print("=== REPORTE DE HORAS SEMANALES DEL EQUIPO ===")
    for recurso in matriz_recursos:
        nombre = recurso[0]
        horas_dias = recurso[1:]
        
        total_horas, clasificacion = calcular_horas_y_clasificar(horas_dias)
        print(f"Recurso: {nombre} | Total horas: {total_horas} | Jornada: {clasificacion}")

def main():
    # Matriz con 4 recursos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    equipo = [
        ["Carlos Gómez", 8, 9, 8, 9, 9],
        ["Laura Martínez", 8, 8, 8, 8, 8],
        ["Andrés Pérez", 7, 8, 7, 8, 6],
        ["Sofía Rodríguez", 9, 9, 8, 9, 8]
    ]
    
    procesar_equipo(equipo)

if __name__ == "__main__":
    main()

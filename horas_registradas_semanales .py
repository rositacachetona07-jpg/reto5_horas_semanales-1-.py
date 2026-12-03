"""
Reto 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022) - UNAD
Problema 5: Control de horas trabajadas por semana

El programa recorre una matriz con las horas trabajadas por cada recurso
de lunes a viernes, calcula el total semanal y clasifica la jornada.
"""

# Constante de negocio: umbral de horas semanales
UMBRAL_HORAS = 40


def calcular_y_clasificar(horas_diarias):
    """
    Recibe la lista de horas de un recurso (lunes a viernes).
    Retorna una tupla (total_horas, clasificacion).
    """
    total = 0
    for horas in horas_diarias:      # estructura repetitiva: suma acumulada
        total += horas

    if total > UMBRAL_HORAS:         # estructura de control: decisión
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion


def mostrar_informe(matriz):
    """Recorre la matriz y muestra el informe de cada recurso."""
    print("=" * 62)
    print("      INFORME DE HORAS SEMANALES POR RECURSO")
    print("=" * 62)
    print(f"{'Recurso':<18}{'Total horas':>12}   {'Clasificación':<18}")
    print("-" * 62)

    for fila in matriz:              # recorre cada recurso (fila)
        nombre = fila[0]
        horas_diarias = fila[1:]     # Lunes a Viernes
        total, clasificacion = calcular_y_clasificar(horas_diarias)
        print(f"{nombre:<18}{total:>12}   {clasificacion:<18}")

    print("=" * 62)


def main():
    # Matriz: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_horas = [
        ["Carlos Pérez", 8, 9, 8, 10, 9],
        ["Laura Gómez",  8, 8, 8, 8, 8],
        ["Andrés Rojas", 7, 8, 6, 8, 9],
        ["María Torres", 10, 9, 10, 8, 9],
    ]
    mostrar_informe(matriz_horas)


if __name__ == "__main__":
    main()


"""
RESULTADO DE LA EJECUCIÓN (python reto5_horas_semanales.py)

==============================================================
      INFORME DE HORAS SEMANALES POR RECURSO
==============================================================
Recurso            Total horas   Clasificación
--------------------------------------------------------------
Carlos Pérez                44   Sobretiempo
Laura Gómez                 40   Horario estándar
Andrés Rojas                38   Horario estándar
María Torres                46   Sobretiempo
==============================================================
"""

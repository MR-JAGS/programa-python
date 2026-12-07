# ==============================================================================
# Nombre del estudiante: Julián Andrés García Samboní
# Grupo: 213022_620
# Programa: Ingeniería de Sistemas
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA - Problema 1
# Código Fuente: autoría propia
# ==============================================================================

# Constantes de la lógica de negocio (umbrales del enunciado)
DURACION_ALTA = 180   # segundos: para "Alto" la duración debe ser mayor a este valor
CLICS_ALTOS = 8       # clics: para "Alto" los clics deben ser mayores a este valor
DURACION_BAJA = 60    # segundos: si la duración es menor a este valor es "Bajo"
CLICS_BAJOS = 3       # clics: si los clics son menores a este valor es "Bajo"


def clasificar_compromiso(duracion, clics):
    """Recibe la duración de la sesión (en segundos) y el número de clics.
    Devuelve la clasificación de compromiso: "Alto", "Bajo" o "Medio"."""
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"
    elif duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe(sesiones):
    """Recorre la matriz de sesiones y muestra el ID del cliente
    con su clasificación final de compromiso."""
    print("=" * 60)
    print(" INFORME DE COMPROMISO DE SESIONES ")
    print("=" * 60)
    print(f"{'ID Cliente':<12}{'Duración (s)':>14}{'Clics':>8}   {'Compromiso':<10}")
    print("-" * 60)

    for fila in sesiones:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        clasificacion = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<12}{duracion:>14}{clics:>8}   {clasificacion:<10}")

    print("=" * 60)


def main():
    # R1: Datos iniciales - matriz con las sesiones de clientes
    # Formato por fila: [ID del Cliente, Duración de la sesión (s), Número de clics]
    sesiones = [
        ["C001", 240, 12],   # Duración > 180 y clics > 8
        ["C002", 45, 10],    # Duración < 60
        ["C003", 120, 5],    # Ninguna condición extrema
        ["C004", 200, 2],    # Clics < 3
        ["C005", 300, 9],    # Duración > 180 y clics > 8
        ["C006", 180, 15],   # Duración igual a 180 (no es mayor)
    ]

    # R2 y R3: Clasificar cada sesión con la función y mostrar el informe
    mostrar_informe(sesiones)


if __name__ == "__main__":
    main()

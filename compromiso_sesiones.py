"""
Fundamentos de Programación (213022) - Fase 5 Evaluación Final POA
Problema 1: Nivel de compromiso de sesiones de clientes
"""

# Matriz de sesiones: [ID del Cliente, Duración (segundos), Número de clics]
sesiones = [
    [101, 250, 12],
    [102, 45, 10],
    [103, 120, 5],
    [104, 200, 6],
    [105, 90, 2],
    [106, 300, 9],
    [107, 60, 3],
]


def clasificar_compromiso(duracion, clics):
    """Devuelve 'Alto', 'Bajo' o 'Medio' según duración y clics."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(matriz):
    """Recorre la matriz y muestra el ID y la clasificación de cada sesión."""
    print("=" * 40)
    print("INFORME DE COMPROMISO DE SESIONES")
    print("=" * 40)
    print(f"{'ID Cliente':<12}{'Clasificación':<15}")
    print("-" * 40)
    for fila in matriz:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<12}{nivel:<15}")
    print("=" * 40)


generar_informe(sesiones)

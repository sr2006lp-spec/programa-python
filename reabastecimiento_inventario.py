"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Estudiante: Leonardo José Palencia Orozco

Problema 3: Reabastecimiento de inventario.

Una matriz almacena el inventario con el formato:
    [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
El programa determina la cantidad exacta que se debe pedir de cada artículo.
"""

# Posiciones de cada dato dentro de una fila de la matriz (evita "números mágicos")
COL_CODIGO = 0
COL_NOMBRE = 1
COL_STOCK_ACTUAL = 2
COL_STOCK_MINIMO = 3


def crear_inventario():
    """Crea y devuelve la matriz de inventario (6 artículos, mínimo pedido: 5)."""
    inventario = [
        ["A001", "Tornillos hexagonales", 120, 200],
        ["A002", "Tuercas M8", 300, 150],
        ["A003", "Arandelas planas", 50, 50],
        ["A004", "Guantes de seguridad", 10, 40],
        ["A005", "Cable eléctrico (metros)", 25, 100],
        ["A006", "Cinta aislante", 0, 20],
    ]
    return inventario


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Módulo principal de la lógica de negocio.

    - Si el stock actual es MENOR que el mínimo: pedir (stock_minimo - stock_actual).
    - Si el stock actual es MAYOR O IGUAL al mínimo: pedir 0.
    """
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


def mostrar_reporte(inventario):
    """Recorre la matriz fila por fila y muestra el nombre y la cantidad a pedir."""
    print("=" * 52)
    print("      REPORTE DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 52)
    print(f"{'Artículo':<30}{'Cantidad a pedir':>20}")
    print("-" * 52)

    articulos_a_pedir = 0

    for fila in inventario:
        nombre = fila[COL_NOMBRE]
        stock_actual = fila[COL_STOCK_ACTUAL]
        stock_minimo = fila[COL_STOCK_MINIMO]

        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<30}{cantidad:>20}")

        if cantidad > 0:
            articulos_a_pedir += 1

    print("-" * 52)
    print(f"Artículos que requieren reabastecimiento: {articulos_a_pedir} de {len(inventario)}")


def main():
    inventario = crear_inventario()
    mostrar_reporte(inventario)


if __name__ == "__main__":
    main()

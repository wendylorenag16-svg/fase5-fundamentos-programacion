# ==============================================================================
# Estudiante: Wendy Lorena Gomez Ospina
# Programa: Ingeniería en Inteligencia Artificial y Ciencias de Datos - UNAD
# Curso: Fundamentos de Programación
# Problema 3: Herramienta de reabastecimiento de inventario
# ==============================================================================

def calcular_cantidad_pedido(stock_actual: int, stock_minimo: int) -> int:
    """
    Determina la cantidad exacta a pedir para un artículo según su stock actual
    y el stock mínimo requerido.

    Args:
        stock_actual (int): Cantidad disponible actualmente en inventario.
        stock_minimo (int): Cantidad mínima requerida en bodega.

    Returns:
        int: Cantidad exacta a solicitar (stock_minimo - stock_actual) si
             stock_actual < stock_minimo, o 0 en caso contrario.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def generar_reporte_pedidos(inventario: list) -> None:
    """
    Recorre la matriz de inventario, calcula las cantidades a reabastecer
    mediante la función calcular_cantidad_pedido y muestra el informe en consola.

    Args:
        inventario (list): Matriz con formato [Código, Nombre, Stock actual, Stock mínimo].
    """
    print("=========================================================================")
    print("                INFORME DE REABASTECIMIENTO DE INVENTARIO                ")
    print("=========================================================================")
    print(f"{'Código':<10} | {'Nombre del Artículo':<24} | {'Actual':<7} | {'Mínimo':<7} | {'A Pedir'}")
    print("-" * 73)

    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_pedido(stock_actual, stock_minimo)
        print(f"{codigo:<10} | {nombre:<24} | {stock_actual:<7} | {stock_minimo:<7} | {cantidad_pedir}")

    print("=========================================================================")


def main() -> None:
    # Matriz con formato: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-001", "Teclado Mecánico RGB", 8, 15],     # Requiere pedir 7 (8 < 15)
        ["ART-002", "Mouse Inalámbrico", 25, 20],       # Requiere pedir 0 (25 >= 20)
        ["ART-003", "Monitor 24 Pulgadas", 4, 10],      # Requiere pedir 6 (4 < 10)
        ["ART-004", "Cable HDMI 2.1", 30, 30],          # Requiere pedir 0 (30 >= 30 - caso borde)
        ["ART-005", "Memoria RAM 16GB DDR5", 3, 12]     # Requiere pedir 9 (3 < 12)
    ]

    generar_reporte_pedidos(inventario)


if __name__ == "__main__":
    main()
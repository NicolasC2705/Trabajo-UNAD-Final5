"""
Universidad Nacional Abierta y a Distancia (UNAD)
Curso: Fundamentos de Programación - 213022
Fase 5 - Evaluación Final POA

Problema 3: Auditoría de inventario y cálculo de cantidad a reabastecer.

Se recibe una matriz con la información de artículos en inventario:
[Código Artículo, Nombre, Stock Actual, Stock Mínimo Requerido]

Para cada artículo se determina la cantidad exacta que debe pedirse:
- Si el Stock Actual es menor al Stock Mínimo, se pide la diferencia
  (Stock Mínimo - Stock Actual).
- Si el Stock Actual es suficiente (mayor o igual al mínimo), no se
  pide nada (cantidad = 0).

Salida: listado con el nombre del artículo y la cantidad exacta a pedir.
"""


def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad_a_pedir = stock_minimo - stock_actual
    else:
        cantidad_a_pedir = 0

    return cantidad_a_pedir


def generar_reporte(inventario):
    
    print("=" * 65)
    print("REPORTE DE PEDIDOS - AUDITORÍA DE INVENTARIO")
    print("=" * 65)
    print(f"{'Código':<10}{'Nombre':<22}{'Stock Actual':<15}{'Cant. a Pedir':<15}")
    print("-" * 65)

    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

        print(f"{codigo:<10}{nombre:<22}{stock_actual:<15}{cantidad_pedir:<15}")

    print("=" * 65)


def main():

    inventario = [
        ["A001", "Teclado USB", 5, 10],
        ["A002", "Mouse Óptico", 15, 8],
        ["A003", "Portatil lenovo", 10, 12],
        ["A004", "Disco SSD 1TB", 20, 12],
        ["A005", "Cable HDMI", 3, 6],
    ]

    generar_reporte(inventario)


if __name__ == "__main__":
    main()
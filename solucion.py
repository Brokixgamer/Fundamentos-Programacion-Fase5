# Fundamentos de Programación - Fase 5
# Problema 3: control y reabastecimiento de inventario.


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Calcula las unidades necesarias para alcanzar el stock mínimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def mostrar_informe(inventario):
    """Recorre la matriz y muestra el informe de reabastecimiento."""
    print("\nINFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 76)
    print(f"{'Código':<8} {'Artículo':<22} {'Actual':>8} {'Mínimo':>8} {'A pedir':>10}")
    print("-" * 76)
    for articulo in inventario:
        codigo, nombre, stock_actual, stock_minimo = articulo
        cantidad = calcular_cantidad_pedir(stock_actual, stock_minimo)
        print(f"{codigo:<8} {nombre:<22} {stock_actual:>8} {stock_minimo:>8} {cantidad:>10}")
    print("=" * 76)


def main():
    # Cada fila: código, nombre, stock actual, stock mínimo requerido.
    inventario = [
        ["A001", "Resistencias", 12, 30],
        ["A002", "Condensadores", 25, 20],
        ["A003", "ESP32", 3, 10],
        ["A004", "Arduino UNO", 5, 5],
        ["A005", "Sensores DHT11", 0, 8]
    ]
    mostrar_informe(inventario)


if __name__ == "__main__":
    main()

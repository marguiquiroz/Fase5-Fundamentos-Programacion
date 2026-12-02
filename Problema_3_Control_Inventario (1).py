# Fase 5 - Evaluacion Final POA
# Curso: Fundamentos de Programacion
# Problema 3: Control de inventario y reabastecimiento
# Estudiante: Margareth Milena Quiroz

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Calcula cuantas unidades se deben solicitar para alcanzar
    el stock minimo requerido.
    """
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


def mostrar_reporte(inventario):
    """Muestra el nombre de cada articulo y la cantidad a solicitar."""
    print("\n========== REPORTE DE REABASTECIMIENTO ==========")
    print("{:<15} {:>15} {:>15} {:>18}".format(
        "Codigo", "Articulo", "Stock actual", "Cantidad a pedir"
    ))
    print("-" * 68)

    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)

        print("{:<15} {:>15} {:>15} {:>18}".format(
            codigo, nombre, stock_actual, cantidad_pedir
        ))

    print("-" * 68)
    print("Nota: cuando la cantidad a pedir es 0, el articulo no necesita reabastecimiento.")


def main():
    # Matriz con cinco articulos: [codigo, nombre, stock actual, stock minimo]
    inventario = [
        ["A001", "Cuadernos", 12, 20],
        ["A002", "Lapiceros", 35, 25],
        ["A003", "Carpetas", 8, 15],
        ["A004", "Borradores", 10, 10],
        ["A005", "Marcadores", 4, 12]
    ]

    mostrar_reporte(inventario)


if __name__ == "__main__":
    main()

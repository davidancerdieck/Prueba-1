#!/usr/bin/env python3
"""
Script para calcular márgenes de ganancia
"""


def calcular_margen_ganancia(precio_venta, costo):
    """
    Calcula el margen de ganancia en porcentaje.

    Margen de ganancia = ((Precio de venta - Costo) / Precio de venta) * 100

    Args:
        precio_venta (float): Precio de venta del producto
        costo (float): Costo del producto

    Returns:
        float: Margen de ganancia en porcentaje
    """
    if precio_venta <= 0:
        raise ValueError("El precio de venta debe ser mayor a 0")

    margen = ((precio_venta - costo) / precio_venta) * 100
    return margen


def calcular_markup(precio_venta, costo):
    """
    Calcula el markup (margen sobre costo) en porcentaje.

    Markup = ((Precio de venta - Costo) / Costo) * 100

    Args:
        precio_venta (float): Precio de venta del producto
        costo (float): Costo del producto

    Returns:
        float: Markup en porcentaje
    """
    if costo <= 0:
        raise ValueError("El costo debe ser mayor a 0")

    markup = ((precio_venta - costo) / costo) * 100
    return markup


def calcular_ganancia(precio_venta, costo):
    """
    Calcula la ganancia neta.

    Args:
        precio_venta (float): Precio de venta del producto
        costo (float): Costo del producto

    Returns:
        float: Ganancia neta
    """
    return precio_venta - costo


def main():
    """Función principal para ejecutar el script de forma interactiva."""
    print("=== Calculadora de Márgenes de Ganancia ===\n")

    try:
        # Solicitar datos al usuario
        costo = float(input("Ingrese el costo del producto: $"))
        precio_venta = float(input("Ingrese el precio de venta: $"))

        # Calcular métricas
        ganancia = calcular_ganancia(precio_venta, costo)
        margen = calcular_margen_ganancia(precio_venta, costo)
        markup = calcular_markup(precio_venta, costo)

        # Mostrar resultados
        print("\n--- Resultados ---")
        print(f"Costo: ${costo:.2f}")
        print(f"Precio de venta: ${precio_venta:.2f}")
        print(f"Ganancia neta: ${ganancia:.2f}")
        print(f"Margen de ganancia: {margen:.2f}%")
        print(f"Markup: {markup:.2f}%")

    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Error inesperado: {e}")


if __name__ == "__main__":
    main()

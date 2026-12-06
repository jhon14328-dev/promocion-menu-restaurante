# -*- coding: utf-8 -*-
"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 2: Promoción en el menú de un restaurante (versión dinámica)

Estudiante: Jhon David Gil Duque

Descripción:
    Un restaurante guarda su menú en una matriz con el formato
    [Nombre del producto, Categoría, Precio base].
    Cada día el usuario ELIGE la categoría objetivo de la promoción
    y el umbral de precio. A los productos que:
        1) pertenecen a la categoría objetivo elegida, y
        2) tienen un precio base MAYOR (estricto) al umbral,
    se les aplica siempre un 15 % de descuento.
    Si no se cumplen ambas condiciones, se mantiene el precio base.
    (Si el usuario ingresa umbral 0, toda la categoría recibe el 15 %.)
"""

# ---------------------------------------------------------------
# CONSTANTE DE LA PROMOCIÓN (fija)
# ---------------------------------------------------------------
DESCUENTO = 0.15   # 15 % de descuento

# ---------------------------------------------------------------
# MATRIZ DEL MENÚ: [Nombre del producto, Categoría, Precio base]
# ---------------------------------------------------------------
menu = [
    ["Bandeja paisa",        "Platos fuertes", 32000],
    ["Sobrebarriga",         "Platos fuertes", 28000],
    ["Lomo de cerdo",        "Platos fuertes", 25000],
    ["Pechuga a la plancha", "Platos fuertes", 22000],
    ["Sancocho de gallina",  "Sopas",          26000],
    ["Ajiaco santafereño",   "Sopas",          18000],
    ["Limonada de coco",     "Bebidas",         9000],
    ["Tres leches",          "Postres",        12000],
]


# ---------------------------------------------------------------
# MÓDULO (FUNCIÓN): calcula el precio final de un producto
# ---------------------------------------------------------------
def calcular_precio_final(precio_base, categoria, categoria_objetivo, umbral):
    """Retorna el precio final de un producto.

    Parámetros:
        precio_base        -- precio base del producto
        categoria          -- categoría a la que pertenece el producto
        categoria_objetivo -- categoría que recibe la promoción hoy
        umbral             -- el precio base debe ser mayor a este valor
    """
    if categoria == categoria_objetivo and precio_base > umbral:
        return precio_base - (precio_base * DESCUENTO)
    return precio_base


def obtener_categorias(matriz):
    """Recorre la matriz y devuelve la lista de categorías sin repetir."""
    categorias = []
    for fila in matriz:
        if fila[1] not in categorias:
            categorias.append(fila[1])
    return categorias


def pedir_categoria(categorias):
    """Muestra las categorías numeradas y valida la opción elegida."""
    print("\nCategorías disponibles:")
    for i in range(len(categorias)):
        print(f"  {i + 1}. {categorias[i]}")
    while True:
        opcion = input("Elija la categoría objetivo del día (número): ").strip()
        if opcion.isdigit() and 1 <= int(opcion) <= len(categorias):
            return categorias[int(opcion) - 1]
        print("  Opción no válida. Intente de nuevo.")


def pedir_umbral():
    """Pide el umbral de precio y valida que sea un número entero >= 0."""
    while True:
        texto = input("Ingrese el precio mínimo para la promoción "
                      "(0 = toda la categoría): $").strip()
        if texto.isdigit():
            return int(texto)
        print("  Valor no válido. Ingrese solo números enteros.")


def formatear_moneda(valor):
    """Devuelve el valor como texto en pesos, ej.: $27.200"""
    return "$" + f"{valor:,.0f}".replace(",", ".")


def mostrar_reporte(matriz, categoria_objetivo, umbral):
    """Imprime nombre, precio base y precio final de cada producto."""
    print("\n" + "=" * 66)
    print("  MENÚ DEL RESTAURANTE - PROMOCIÓN DEL 15 %")
    print(f"  Categoría objetivo: {categoria_objetivo} | "
          f"Precio base mayor a {formatear_moneda(umbral)}")
    print("=" * 66)
    print(f"{'Producto':<24}{'Precio base':>14}{'Precio final':>15}{'Promo':>9}")
    print("-" * 66)

    # Se recorre cada fila de la matriz con un ciclo for
    for fila in matriz:
        nombre = fila[0]
        categoria = fila[1]
        precio_base = fila[2]

        precio_final = calcular_precio_final(
            precio_base, categoria, categoria_objetivo, umbral
        )

        if precio_final < precio_base:
            promo = "Sí"
        else:
            promo = "No"

        print(f"{nombre:<24}{formatear_moneda(precio_base):>14}"
              f"{formatear_moneda(precio_final):>15}{promo:>9}")

    print("=" * 66)


# ---------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------
def main():
    print("Bienvenido al sistema de promociones del restaurante")
    categorias = obtener_categorias(menu)

    continuar = "s"
    while continuar == "s":
        categoria_objetivo = pedir_categoria(categorias)
        umbral = pedir_umbral()
        mostrar_reporte(menu, categoria_objetivo, umbral)

        continuar = input("\n¿Desea elegir otra promoción? (s/n): ").strip().lower()
        while continuar not in ("s", "n"):
            continuar = input("Responda 's' o 'n': ").strip().lower()

    print("Hasta pronto.")


if __name__ == "__main__":
    main()
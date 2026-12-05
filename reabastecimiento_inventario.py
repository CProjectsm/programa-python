# Fase 5 - Evaluación Final POA
# Curso: Fundamentos de Programación (213022)
# Problema 3: Reabastecimiento de inventario


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
  """Calcula la cantidad exacta a pedir si el stock actual es menor al mínimo."""
  if stock_actual < stock_minimo:
    return stock_minimo - stock_actual
  else:
    return 0


def procesar_inventario(inventario):
  """Recorre la matriz de artículos y muestra la cantidad a solicitar."""
  print("=== REPORTE DE REABASTECIMIENTO DE INVENTARIO ===")
  for item in inventario:
    codigo = item[0]
    nombre = item[1]
    stock_actual = item[2]
    stock_minimo = item[3]

    cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
    print(f"[{codigo}] {nombre} -> Cantidad a pedir: {cantidad_pedir}")


def main():
  # Matriz con 5 artículos: [Código, Nombre, Stock actual, Stock mínimo]
  inventario = [
      ["ART01", "Teclado mecánico", 4, 10],
      ["ART02", "Mouse inalámbrico", 15, 10],
      ["ART03", "Cable HDMI", 8, 8],
      ["ART04", "Memoria USB 64GB", 3, 12],
      ["ART05", "Diadema gamer", 2, 6],
  ]

  procesar_inventario(inventario)


if __name__ == "__main__":
  main()

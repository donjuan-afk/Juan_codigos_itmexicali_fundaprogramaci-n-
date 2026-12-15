def control_inventario():
  print("=" * 40)
  print("      SISTEMA DE CONTROL DE INVENTARIO   ")
  print("=" * 40)
  print('Ingresa los productos. Escribe "salir" para terminar.\n')

  inventario = []

  # Estructura iterativa (while) para repetir el proceso hasta que se escriba "salir"
  while True:
    # 1. Solicitar datos al usuario con input()
    nombre = input(
        "Nombre del producto (o escribe 'salir' para finalizar): "
    ).strip()

    # Condición de salida
    if nombre.lower() == "salir":
      break

    if not nombre:
      print("El nombre no puede estar vacío. Inténtalo de nuevo.\n")
      continue

    try:
      cantidad = int(input(f"Cantidad disponible de '{nombre}': "))
      precio = float(input(f"Precio unitario de '{nombre}' ($): "))

      if cantidad < 0 or precio < 0:
        print(" La cantidad y el precio deben ser valores positivos.\n")
        continue

    except ValueError:
      print(
          "Error: Debes ingresar un número válido para la cantidad y el"
          " precio.\n"
      )
      continue

    # Guardar el producto como un diccionario dentro de una lista
    producto = {"nombre": nombre, "cantidad": cantidad, "precio": precio}
    inventario.append(producto)
    print(f"Producto '{nombre}' agregado exitosamente.\n")

  # Validar si se ingresaron productos
  if len(inventario) == 0:
    print("\nNo se registraron productos en el inventario.")
    return

  # Procesar resultados
  total_productos = 0
  producto_mas_caro = inventario[0]

  # Estructura iterativa (for) para recorrer el inventario
  for item in inventario:
    total_productos += item["cantidad"]

    # 2. Estructuras selectivas (if) para encontrar el producto más caro
    if item["precio"] > producto_mas_caro["precio"]:
      producto_mas_caro = item

  # 4. Mostrar resultados con print() y f-strings
  print("\n" + "=" * 40)
  print("           RESUMEN DEL INVENTARIO       ")
  print("=" * 40)
  print(f"Total de unidades en stock: {total_productos}")
  print(
      f" Producto más caro: {producto_mas_caro['nombre']} "
      f"(Precio: ${producto_mas_caro['precio']:.2f} c/u)"
  )
  print("=" * 40)


if __name__ == "__main__":
  control_inventario() 
  
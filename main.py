from funciones import *

# Inicializamos la base de datos al arrancar
inicializar_db()

lista_menu_opciones = [
    "1. Insertar producto", 
    "2. Visualizar productos existentes", 
    "3. Actualizar producto por ID", 
    "4. Eliminar producto por ID", 
    "5. Buscar producto por ID", 
    "6. Reporte de stock", 
    "7. Salir"
]

while True:
    print("\n" + "="*30)
    print("  GESTIÓN DE INVENTARIO")
    print("="*30)
    
    for opcion in lista_menu_opciones:
        print(opcion)

    opcion_usuario = input("\nIngresar una opción para continuar (1-7): ").strip()

    match(opcion_usuario):
        case "1":
            insertar_valores()

        case "2":
            recorrer_productos(obtener_productos_bd())

        case "3":
            id_producto = input("Ingresar ID del producto a actualizar: ")
            resultado_act = actualizar_producto_por_id(id_producto)
            if resultado_act:
                modificar_campo(*resultado_act)

        case "4":
            id_producto = input("Ingresar ID del producto a eliminar: ")
            eliminar_producto_por_id(id_producto)

        case "5":
            id_producto = input("Ingresar ID del producto a buscar: ")
            resultado = buscar_producto_por_id(id_producto)
            if resultado:
                print(f"\n--- Resultado de búsqueda (ID: {id_producto}) ---")
                recorrer_productos(resultado)
            else:
                print(f"Aviso: No se encontró el producto con ID {id_producto}")

        case "6":
            cantidad_stock_minimo = input("Ingresar umbral máximo de stock para el reporte: ")
            reporte = reportar_stock(cantidad_stock_minimo)
            if reporte:
                recorrer_productos(reporte)
            else:
                print("No hay productos que coincidan con ese umbral.")

        case "7":
            print("Cerrando el sistema. ¡Hasta luego!")
            break
        
        case _:
            print("ERROR: Opción no válida. Por favor, ingrese un número del 1 al 7.")
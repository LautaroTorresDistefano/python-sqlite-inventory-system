import sqlite3
from validaciones import *

def inicializar_db():
    """Establece la conexión con SQLite y crea la estructura de la tabla 'productos' si no existe.

    Returns:
        None: La función no retorna valores; imprime el estado de la conexión en consola.
    """
    try:
        with sqlite3.connect("bd_productos.db") as conexion:
            cursor = conexion.cursor()
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                descripcion TEXT,
                cantidad INTEGER,
                precio REAL,
                categoria TEXT
            )
            """)
            conexion.commit()
            print("Base de datos lista para usar.")
    except Exception as e:
        print(f"Error al inicializar la base de datos: {e}")

#1 Registrar nuevos productos
def insertar_valores() -> None:
    """Coordina la obtención de datos validados y su posterior inserción en la base de datos.

    Returns:
        None: La función no retorna valores; informa el éxito o fracaso de la operación por consola.
    """
    datos_producto = solicitar_datos()

    if not datos_producto:
        print("ERROR- no se pudo completar la carga de los datos")
        return

    nombre, descripcion, cantidad, precio, categoria = datos_producto
    
    try:
        with sqlite3.connect("bd_productos.db") as conexion:
            cursor = conexion.cursor()

            cursor.execute("""
            INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria)
            VALUES (?, ?, ?, ?, ?)
            """, (nombre, descripcion, cantidad, precio, categoria))

            conexion.commit() 
            print("Operación exitosa")
            
    except sqlite3.Error as e:
        print(e)
        
    except Exception as e:
        print(e)

#2 Visualizar datos de los productos registrados
def obtener_productos_bd():
    """Extrae la totalidad de los registros de productos desde la base de datos.

    Returns:
        list: Una colección de objetos sqlite3.Row que contienen los datos de cada producto.
    """
    with sqlite3.connect("bd_productos.db") as conexion:
        conexion.row_factory = sqlite3.Row 
        cursor = conexion.cursor()
        cursor.execute("""SELECT * FROM productos""")
        return cursor.fetchall()

def recorrer_productos(lista_productos):
    """Itera sobre una lista de productos para mostrar sus atributos de manera organizada en consola.

    Args:
        lista_productos (list): Una lista de registros (usualmente objetos sqlite3.Row o diccionarios).

    Returns:
        None: La función imprime los datos directamente; no tiene valor de retorno.
    """
    if lista_productos:
        for producto in lista_productos:
            print("--- Producto ---")
            for nombre_campo in producto.keys():
                print(f"{nombre_campo}: {producto[nombre_campo]}")

#3 Actualizar datos de productos
def actualizar_producto_por_id(id_buscado):
    """Busca un producto por ID y permite al usuario seleccionar qué columnas desea modificar.

    Args:
        id_buscado (str | int): El identificador único del producto que se desea editar.

    Returns:
        tuple | None: Una tupla con (id_buscado, lista_campos_a_modificar) si tiene éxito, 
                      o None si ocurre un error.
    """
    try:
        with sqlite3.connect("bd_productos.db") as conexion:
            id_buscado = int(id_buscado)
            cursor = conexion.cursor()
            cursor.execute("""SELECT * FROM productos WHERE id = ?""", (id_buscado,))
            campos_bd = [columna[0] for columna in cursor.description]
            campos_modificables = campos_bd[1:]
            lista_campos_a_modificar = []
            producto = cursor.fetchall()

            for campo in campos_modificables:
                respuesta_usuario = input(f"Desea modificar el campo '{campo}'? (s/n): ").lower()
                if(respuesta_usuario == "s"): lista_campos_a_modificar.append(campo)

            return id_buscado, lista_campos_a_modificar
    except Exception as e:
        print(e)

def modificar_campo(id_buscado: int, lista_campos_a_modificar: list) -> bool:
    """Construye y ejecuta una sentencia SQL dinámica para actualizar campos específicos de un producto.

    Args:
        id_buscado (int): El ID del producto a actualizar.
        lista_campos_a_modificar (list): Lista de nombres de las columnas que el usuario decidió editar.

    Returns:
        bool: True si la actualización afectó al menos una fila, False si no se seleccionaron campos o hubo un fallo.
    """
    if not lista_campos_a_modificar:
        print("No se seleccionaron campos para modificar.")
        return False

    partes_de_la_sentencia = [] 
    valores_para_execute = [] 

    config_validacion = {
        "nombre": (validar_string, "Nuevo nombre: ", "Error: El nombre no puede estar vacío.", False),
        "descripcion": (validar_string, "Nueva descripción: ", "", True),
        "cantidad": (validar_numero_positivo, "Nueva cantidad: ", "Error: Debe ser un entero positivo.", False),
        "precio": (validar_numero_positivo, "Nuevo precio: ", "Error: Debe ser un número positivo.", False),
        "categoria": (validar_string, "Nueva categoría: ", "Error: La categoría no puede estar vacía.", False)
    }

    for campo in lista_campos_a_modificar:
        if campo in config_validacion:
            func, msg, err, vacio = config_validacion[campo]
            valor_validado = validar_y_solicitar_datos(func, msg, err, vacio)
            partes_de_la_sentencia.append(f"{campo} = ?")
            valores_para_execute.append(valor_validado)
    
    cuerpo_sql = ", ".join(partes_de_la_sentencia)
    valores_para_execute.append(id_buscado)
    
    try:
        with sqlite3.connect("bd_productos.db") as conexion:
            cursor = conexion.cursor()
            consulta_final = f"UPDATE productos SET {cuerpo_sql} WHERE id = ?"
            
            cursor.execute(consulta_final, valores_para_execute)
            conexion.commit()
            
            if cursor.rowcount > 0:
                print(f"Producto ID {id_buscado} actualizado con éxito.")
                return True
            else:
                print("No se encontró el producto para actualizar.")
                return False
    except Exception as e:
        print(f"Error al actualizar: {e}")
        return False

#4 Eliminación de productos
def eliminar_producto_por_id(id_producto: int) -> bool:
    """Elimina un registro específico de la base de datos utilizando su identificador único.

    Args:
        id_producto (int): El ID del producto que se desea remover del sistema.

    Returns:
        bool: True si el producto fue eliminado exitosamente, False si el ID no existía.
    """
    try:
        id_buscado = int(id_producto)
        with sqlite3.connect("bd_productos.db") as conexion:
            cursor = conexion.cursor()
            cursor.execute("""DELETE FROM productos WHERE id = ?""", (id_buscado,))
            filas_eliminadas = cursor.rowcount
            conexion.commit()
            
            if filas_eliminadas > 0:
                print(f"Producto con ID:{id_buscado} eliminado correctamente")
                return True
            else:
                print(f"No existe un producto con ID:{id_buscado}")
                return False
            
    except Exception as e:
        print(e)
        return False

#5 Búsqueda de productos
def buscar_producto_por_id(id_producto: int):
    """Localiza y recupera la información de un producto específico basado en su ID.

    Args:
        id_producto (int): El identificador único a buscar en la tabla de productos.

    Returns:
        list: Una lista que contiene el objeto Row del producto encontrado, o una lista vacía si no hay resultados.
    """
    try:
        id_buscado = int(id_producto)
        with sqlite3.connect("bd_productos.db") as conexion:
            conexion.row_factory = sqlite3.Row
            cursor = conexion.cursor()
            cursor.execute("""SELECT * FROM productos WHERE id = ?""", (id_buscado,))
            return cursor.fetchall() 
    except Exception as e:
        print(f"Error en búsqueda: {e}")
        return []

#6 Reporte de stock crítico
def reportar_stock(umbral_maximo: int):
    try:
        umbral_maximo = int(umbral_maximo)
        with sqlite3.connect("bd_productos.db") as conexion:
            conexion.row_factory = sqlite3.Row
            cursor = conexion.cursor()
            # El motor de SQL filtra los datos antes de enviarlos a Python
            cursor.execute("SELECT * FROM productos WHERE cantidad <= ?", (umbral_maximo,))
            return cursor.fetchall()
    except Exception as e:
        print(f"Error al reportar stock: {e}")
        return []
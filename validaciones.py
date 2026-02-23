def validar_string(cadena: str, puede_estar_vacio: bool) -> str | bool:
    """Valida y limpia una entrada de texto, verificando si cumple con el requisito de contenido.

    Args:
        cadena (str): La cadena de texto a validar.
        puede_estar_vacio (bool): Indica si se permite que el campo sea un string vacío o solo espacios.

    Returns:
        str | bool: Retorna el string sin espacios en los extremos si es válido, 
                    un string vacío si se permite, o False si la validación falla.
    """
    cadena_sin_espacios = cadena.strip()
    if(cadena_sin_espacios == "" and puede_estar_vacio == True):
        return "" 

    elif len(cadena_sin_espacios) > 0:
        return cadena_sin_espacios
    
    else:
        return False

def validar_numero_positivo(cadena: str, puede_estar_vacio: bool = False) -> bool | float | int:
    """Verifica que una cadena represente un número mayor a cero y realiza la conversión de tipo.

    Args:
        cadena (str): El texto que representa el número a validar.
        puede_estar_vacio (bool): Determina si se admite una entrada vacía, retornando 0 en ese caso.

    Returns:
        bool | float | int: Retorna el número convertido (int o float) si es positivo, 
                            0 si está vacío y se permite, o False si no es válido.
    """
    if not cadena.strip() and puede_estar_vacio:
        return 0
    try:
        valor = float(cadena)
        if valor > 0:
            return int(valor) if valor.is_integer() else valor
        return False
    except ValueError:
        return False

def validar_y_solicitar_datos(funcion_validacion, mensaje: str, mensaje_error: str, puede_estar_vacio: bool = False):
    """Gestiona el ciclo de entrada de datos por consola, repitiendo la solicitud hasta que la validación sea exitosa.

    Args:
        funcion_validacion (callable): La función de validación que se aplicará a la entrada.
        mensaje (str): El mensaje descriptivo para pedir el dato al usuario.
        mensaje_error (str): El mensaje que se mostrará en caso de que el dato sea inválido.
        puede_estar_vacio (bool): Define si la validación debe permitir campos vacíos.

    Returns:
        Any: El valor validado y procesado por la función de validación correspondiente.
    """
    while True: # -> Bucle
        entrada_usuario = input(mensaje)
        resultado = funcion_validacion(entrada_usuario, puede_estar_vacio)
        
        if resultado is not False:
            return resultado
        
        else:
            print(f"{mensaje_error}")

def solicitar_datos():
    """Coordina la solicitud secuencial de todos los atributos de un producto, asegurando que cada uno sea válido.

    Returns:
        list: Una lista que contiene los valores validados de nombre, descripción, cantidad, precio y categoría.
    """
    lista_atributos_producto = []
    
    print("Estas ingresando un nuevo producto...")

    nombre_producto = validar_y_solicitar_datos(validar_string, "Introducir nombre: ","ERROR- El nombre del producto no puede estar vacio.")
    
    descripcion_producto = validar_y_solicitar_datos(validar_string, "Introducir descripción: ","ERROR- La descripción no puede estar vacia.", puede_estar_vacio=True)
    
    cantidad_producto = validar_y_solicitar_datos(validar_numero_positivo, "Introducir cantidad (> 0): ","ERROR- La cantidad debe ser un numero entero positivo.")
    
    precio_producto = validar_y_solicitar_datos(validar_numero_positivo, "Introducir precio (> 0): ","ERROR- El precio debe ser un numero positivo (entero o decimal).")
    
    categoria_producto = validar_y_solicitar_datos(validar_string, "Introducir categoria: ","ERROR- La categoría no puede estar vacia.")
    
    lista_atributos_producto.append(nombre_producto)
    lista_atributos_producto.append(descripcion_producto)
    lista_atributos_producto.append(cantidad_producto)
    lista_atributos_producto.append(precio_producto)
    lista_atributos_producto.append(categoria_producto)

    return lista_atributos_producto
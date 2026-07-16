# DICCIONARIOS

productos = {
    'M001': ['Alimento Premium', 'comida', 'DogPlus', 10.0, True, False],
    'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8.0, False, False],
    'M003': ['Snack Dental', 'snack', 'BiteJoy', 1.0, True, True],
    'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
    'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
    'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2.0, False, False]
}

stock = {
    'M001': [32990, 12],
    'M002': [9990, 0],
    'M003': [5490, 25],
    'M004': [7990, 5],
    'M005': [11990, 7],
    'M006': [24990, 3]
}



#FUNCIONES
# Opción 1:
def unidades_categoria(categoria):
    total_unidades = 0
    categoria_busqueda = categoria.strip().lower()
    
    for cod_prod, datos in productos.items():
        cat_producto = datos[1].lower()
        if cat_producto == categoria_busqueda:
            if cod_prod in stock:
                total_unidades += stock[cod_prod][1]
                
    print(f"El total de unidades disponibles es: {total_unidades}")


# Opción 2: 
def busqueda_precio(p_min, p_max):
    resultados = []
    for cod_prod, datos_stock in stock.items():
        precio = datos_stock[0]
        unidades = datos_stock[1]
        
        if p_min <= precio <= p_max and unidades > 0:
            if cod_prod in productos:
                nombre = productos[cod_prod][0]
                resultados.append(f"{nombre}--{cod_prod}")
                
    if len(resultados) > 0:
        resultados.sort() 
        print(f"Los productos encontrados son: {resultados}")
    else:
        print("No hay productos en ese rango de precios.")


# Opción 3: 
def actualizar_precio(codigo, nuevo_precio):
    # La búsqueda de código no distingue mayúsculas y minúsculas
    codigo_upper = codigo.upper()
    if codigo_upper in stock:
        stock[codigo_upper][0] = nuevo_precio
        return True
    return False


# Opción 5:
def eliminar_producto(codigo):
    codigo_upper = codigo.upper()
    if codigo_upper in productos and codigo_upper in stock:
        del productos[codigo_upper]
        del stock[codigo_upper]
        return True
    return False


# Opción 4
def agregar_producto(codigo, nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro, precio, unidades):
    codigo_upper = codigo.upper()
    if codigo_upper in productos or codigo_upper in stock:
        return False
    
    
    productos[codigo_upper] = [nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro]
    
    stock[codigo_upper] = [precio, unidades]
    return True



# FUNCIONES DE VALIDACIÓN

def validar_codigo(codigo):
    if not codigo or codigo.isspace():
        return False
    if codigo.upper() in productos:
        return False
    return True

def validar_nombre(nombre):
    return bool(nombre and not nombre.isspace())

def validar_categoria(categoria):
    return bool(categoria and not categoria.isspace())

def validar_marca(marca):
    return bool(marca and not marca.isspace())

def validar_peso_kg(peso_kg):
    try:
        valor = float(peso_kg)
        return valor > 0
    except ValueError:
        return False

def validar_es_importado(es_importado):
    return es_importado.lower() in ['s', 'n']

def validar_es_para_cachorro(es_para_cachorro):
    return es_para_cachorro.lower() in ['s', 'n']

def validar_precio(precio):
    try:
        
        valor = int(precio)
        return valor > 0
    except ValueError:
        return False

def validar_unidades(unidades):
    try:
        valor = int(unidades)
        return valor >= 0
    except ValueError:
        return False



# PROGRAMA PRINCIPAL

def menu_principal():
    while True:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Unidades por categoría")
        print("2. Búsqueda de productos por rango de precio")
        print("3. Actualizar precio de producto")
        print("4. Agregar producto")
        print("5. Eliminar producto")
        print("6. Salir")
        print("=====================================")
        
        opcion = input("Ingrese opción: ")
        
        if opcion == "1":
            cat_input = input("Ingrese categoría a consultar: ")
            unidades_categoria(cat_input)
            
        elif opcion == "2":
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    
                    if p_min < 0 or p_max < 0 or p_min > p_max:
                        print("Debe ingresar valores coherentes (mayores a cero y mínimo <= máximo)")
                        continue
                        
                    busqueda_precio(p_min, p_max)
                    break
                except ValueError:
                    print("Debe ingresar valores enteros")
                    
        elif opcion == "3":
            while True:
                cod_input = input("Ingrese código del producto: ").strip()
                
                # Validación de precio entero positivo
                nuevo_precio_str = input("Ingrese nuevo precio: ").strip()
                if not nuevo_precio_str.isdigit():
                    print("El precio debe ser un número entero positivo.")
                    # Preguntar si desea intentar nuevamente
                    op_reintentar = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                    if op_reintentar == 'n':
                        break
                    continue
                
                nuevo_precio = int(nuevo_precio_str)
                if nuevo_precio <= 0:
                    print("El precio debe ser un número entero mayor que cero.")
                    op_reintentar = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                    if op_reintentar == 'n':
                        break
                    continue
                
                # Llamado a la función de lógica
                exito = actualizar_precio(cod_input, nuevo_precio)
                if exito:
                    print("Precio actualizado")
                else:
                    print("El código no existe")
                    
                op_reintentar = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                if op_reintentar == 'n':
                    break
                    
        elif opcion == "4":
            # Lectura de variables para la validación
            cod_val = input("Ingrese código del producto: ").strip()
            nom_val = input("Ingrese nombre: ").strip()
            cat_val = input("Ingrese categoría: ").strip()
            mar_val = input("Ingrese marca: ").strip()
            peso_val = input("Ingrese peso (kg): ").strip()
            imp_val = input("¿Es importado? (s/n): ").strip()
            cach_val = input("¿Es para cachorro? (s/n): ").strip()
            prec_val = input("Ingrese precio: ").strip()
            unid_val = input("Ingrese unidades: ").strip()
            
            # Validación e información de errores en el programa principal
            if not validar_codigo(cod_val):
                # Distinguir si es vacío o si ya existe
                if not cod_val or cod_val.isspace():
                    print("Error: El código no puede estar vacío.")
                else:
                    print("El código ya existe")
                continue
                
            if not validar_nombre(nom_val):
                print("Error: El nombre no puede estar vacío.")
                continue
                
            if not validar_categoria(cat_val):
                print("Error: La categoría no puede estar vacía.")
                continue
                
            if not validar_marca(mar_val):
                print("Error: La marca no puede estar vacía.")
                continue
                
            if not validar_peso_kg(peso_val):
                print("Error: El peso debe ser un número mayor que cero.")
                continue
                
            if not validar_es_importado(imp_val):
                print("Error: Debe ingresar 's' o 'n' para indicar si es importado.")
                continue
                
            if not validar_es_para_cachorro(cach_val):
                print("Error: Debe ingresar 's' o 'n' para indicar si es para cachorro.")
                continue
                
            if not validar_precio(prec_val):
                print("Error: El precio debe ser un número entero mayor que cero.")
                continue
                
            if not validar_unidades(unid_val):
                print("Error: Las unidades deben ser un número entero mayor o igual a cero.")
                continue
            
            # Conversión de tipos tras pasar con éxito las validaciones
            es_importado_bool = True if imp_val.lower() == 's' else False
            es_para_cachorro_bool = True if cach_val.lower() == 's' else False
            peso_kg_float = float(peso_val)
            precio_int = int(prec_val)
            unidades_int = int(unid_val)
            
            # Ejecución de la lógica de guardado
            agregado = agregar_producto(
                cod_val, nom_val, cat_val, mar_val, peso_kg_float,
                es_importado_bool, es_para_cachorro_bool, precio_int, unidades_int
            )
            
            if agregado:
                print("Producto agregado")
            else:
                print("El código ya existe")
                
        elif opcion == "5":
            cod_eliminar = input("Ingrese el código del producto a eliminar: ").strip()
            exito = eliminar_producto(cod_eliminar)
            if exito:
                print("Producto eliminado")
            else:
                print("El código no existe")
                
        elif opcion == "6":
            print("Programa finalizado.")
            break
            
        else:
            print("Debe seleccionar una opción válida")


if __name__ == "__main__":
    menu_principal()
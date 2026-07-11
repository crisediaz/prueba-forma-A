  # =====================================================================
# 1. DICCIONARIOS INICIALES (DATOS DEL SISTEMA)
# =====================================================================
juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate']
}

inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0], 
    'G003': [42990, 3],
    'G004': [14990, 5], 
    'G005': [17990, 9],  
    'G006': [39990, 2]
}

# =====================================================================
# 2. FUNCIONES DE VALIDACIÓN (OPCIÓN 4)
# =====================================================================
def validar_texto(texto):
    # Auxiliar para comprobar campos de texto no vacíos
    return texto.strip() != ""

def validar_codigo(codigo):
    if not validar_texto(codigo):
        return False
    # Verificación insensible a mayúsculas
    return codigo.upper() not in juegos

def validar_titulo(titulo):
    return validar_texto(titulo)

def validar_plataforma(plataforma):
    return validar_texto(plataforma)

def validar_genero(genero):
    return validar_texto(genero)

def validar_clasificacion(clasificacion):
    return clasificacion in ['E', 'T', 'M']

def validar_multiplayer(mp):
    return mp.lower() in ['s', 'n']

def validar_editor(editor):
    return validar_texto(editor)

def validar_precio(precio):
    try:
        val = int(precio)
        return val > 0
    except ValueError:
        return False

def validar_stock(stock):
    try:
        val = int(stock)
        return val >= 0
    except ValueError:
        return False

# =====================================================================
# 3. FUNCIONES DEL SISTEMA (LÓGICA DE NEGOCIO)
# =====================================================================

def stock_plataforma(plataforma):
    """Opción 1: Muestra el total de stock disponible para una plataforma."""
    total_stock = 0
    plataforma_buscar = plataforma.strip().lower()
    
    for cod, datos in juegos.items():
        # datos[1] representa la plataforma
        if datos[1].lower() == plataforma_buscar:
            if cod in inventario:
                total_stock += inventario[cod][1] # El segundo elemento es el stock
                
    print(f"El total de stock disponibles es: {total_stock}")


def busqueda_precio(p_min, p_max):
    """Opción 2: Busca juegos en un rango de precios y con stock > 0."""
    resultados = []
    
    for cod, datos_inv in inventario.items():
        precio = datos_inv[0]
        stock = datos_inv[1]
        
        if p_min <= precio <= p_max and stock > 0:
            if cod in juegos:
                titulo = juegos[cod][0]
                resultados.append(f"{titulo}--{cod}")
                
    if resultados:
        # Se ordena alfabéticamente por el formato "Titulo--Codigo"
        resultados.sort()
        print(f"Los juegos encontrados son: {resultados}")
    else:
        print("No hay juegos en ese rango de precios.")


def actualizar_precio(codigo, nuevo_precio):
    """Opción 3: Actualiza el precio de un juego existente."""
    cod_upper = codigo.upper()
    if cod_upper in inventario:
        inventario[cod_upper][0] = nuevo_precio
        return True
    return False


def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):
    """Opción 4: Inserta un nuevo videojuego en el sistema."""
    cod_upper = codigo.upper()
    if cod_upper in juegos:
        return False
        
    # Convertir multiplayer a booleano
    mp_bool = True if multiplayer.lower() == 's' else False
    
    # Agregar a juegos e inventario
    juegos[cod_upper] = [titulo, plataforma, genero, clasificacion, mp_bool, editor]
    inventario[cod_upper] = [int(precio), int(stock)]
    return True


def eliminar_juego(codigo):
    """Opción 5: Elimina un videojuego de ambos diccionarios."""
    cod_upper = codigo.upper()
    if cod_upper in juegos and cod_upper in inventario:
        del juegos[cod_upper]
        del inventario[cod_upper]
        return True
    return False

# =====================================================================
# 4. PROGRAMA PRINCIPAL (MENÚ E INTERACCIÓN)
# =====================================================================
def programa_principal():
    while True:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Stock por plataforma")
        print("2. Búsqueda de juegos por rango de precio")
        print("3. Actualizar precio de juego")
        print("4. Agregar juego")
        print("5. Eliminar juego")
        print("6. Salir")
        print("=====================================")
        
        opcion = input("Ingrese opción: ").strip()
        
        if opcion == "1":
            plat = input("Ingrese plataforma a consultar: ")
            stock_plataforma(plat)
            
        elif opcion == "2":
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                        break
                    else:
                        print("Debe ingresar valores válidos (mínimo menor o igual al máximo).")
                except ValueError:
                    print("Debe ingresar valores enteros")
            busqueda_precio(p_min, p_max)
            
        elif opcion == "3":
            while True:
                cod = input("Ingrese código del juego: ")
                precio_in = input("Ingrese nuevo precio: ")
                
                # Validar que el precio sea un entero positivo
                if validar_precio(precio_in):
                    precio_int = int(precio_in)
                    exito = actualizar_precio(cod, precio_int)
                    if exito:
                        print("Precio actualizado")
                    else:
                        print("El código no existe")
                else:
                    print("Precio inválido. Debe ser un entero mayor a cero.")
                    
                resp = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                if resp != 's':
                    break
                    
        elif opcion == "4":
            cod = input("Ingrese código del juego: ")
            if not validar_codigo(cod):
                print("Error: Código vacío o ya existente en el sistema.")
                continue
                
            tit = input("Ingrese título: ")
            if not validar_titulo(tit):
                print("Error: El título no puede estar vacío.")
                continue
                
            plat = input("Ingrese plataforma: ")
            if not validar_plataforma(plat):
                print("Error: La plataforma no puede estar vacía.")
                continue
                
            gen = input("Ingrese género: ")
            if not validar_genero(gen):
                print("Error: El género no puede estar vacío.")
                continue
                
            clas = input("Ingrese clasificación: ").upper()
            if not validar_clasificacion(clas):
                print("Error: La clasificación debe ser 'E', 'T' o 'M'.")
                continue
                
            mp = input("¿Es multiplayer? (s/n): ")
            if not validar_multiplayer(mp):
                print("Error: Debe responder con 's' o 'n'.")
                continue
                
            edit = input("Ingrese editor: ")
            if not validar_editor(edit):
                print("Error: El editor no puede estar vacío.")
                continue
                
            prec = input("Ingrese precio: ")
            if not validar_precio(prec):
                print("Error: El precio debe ser un número entero mayor que cero.")
                continue
                
            stk = input("Ingrese stock: ")
            if not validar_stock(stk):
                print("Error: El stock debe ser un número entero mayor o igual a cero.")
                continue
                
            # Si pasó todas las validaciones individuales, se registra
            if agregar_juego(cod, tit, plat, gen, clas, mp, edit, prec, stk):
                print("Juego agregado")
            else:
                print("El código ya existe")
                
        elif opcion == "5":
            cod = input("Ingrese código del juego que desea eliminar: ")
            if eliminar_juego(cod):
                print("Juego eliminado")
            else:
                print("El código no existe")
                
        elif opcion == "6":
            print("Programa finalizado.")
            break
            
        else:
            print("Debe seleccionar una opción válida")

# Ejecución del programa
if __name__ == "__main__":
    programa_principal()

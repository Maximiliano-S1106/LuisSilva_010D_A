juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate'],
}
inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2],
}
def leer_opcion():
    try:
        op = int(input("Ingrese opcion: "))
        return op
    except:
        print("Debe ingresar un numero")
        return 0
def stock_plataforma(plataforma):
    plataforma = input("Ingrese plataforma: ")
    total = 0
    for codigo in juegos:

        if juegos[codigo][1].lower() == plataforma.lower():
            total = total + inventario[codigo][1]
    print("Stock:",total)
def busqueda_precio(p_min, p_max):
    try:
        p_min = int(input("Precio minimo: "))
        p_max = int(input("Precio maximo: "))
        lista = []
        for codigo in inventario:
            precio = inventario[codigo][0]
            stock = inventario[codigo][1]
            if precio >= p_min and precio <= p_max and stock > 0:

                lista.append(juegos[codigo][0]+"-"+codigo)
        print(lista)
    except:
        print("Debe ingresar valores enteros")
def actualizar_precio():
    codigo = input("Codigo: ")
    if codigo in inventario:
        nuevo = int(input("Nuevo precio: "))
        inventario[codigo][0] = nuevo
        print("Precio actualizado")
    else:
        print("Codigo no existe")
def agregar_juego():
    codigo = input("Codigo: ")
    if codigo in juegos:
        print("Codigo repetido")
    else:
        titulo = input("Titulo: ")
        plataforma = input("Plataforma: ")
        genero = input("Genero: ")
        clasificacion = input("Clasificacion: ")
        multi = input("Multiplayer s/n: ")
        editor = input("Editor: ")
        precio = int(input("Precio: "))
        stock = int(input("Stock: "))
        if multi == "s":
            multi = True
        else:
            multi = False
        juegos[codigo]=[titulo,plataforma,genero,clasificacion,multi,editor]
        inventario[codigo]=[precio,stock]
        print("Juego agregado")
def eliminar_juego():
    codigo = input("Codigo: ")
    if codigo in juegos:
        del juegos[codigo]
        del inventario[codigo]
        print("Juego eliminado")
    else:
        print("No existe")
while opcion != 6:
    print("")
    print("1. Stock plataforma")
    print("2. Buscar precio")
    print("3. Actualizar precio")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")

    opcion = leer_opcion()

    if opcion == 1:
        stock_plataforma()
    elif opcion == 2:
        busqueda_precio()
    elif opcion == 3:
        actualizar_precio()
    elif opcion == 4:
        agregar_juego()
    elif opcion == 5:
        eliminar_juego()
    elif opcion == 6:
        print("Programa finalizado")
    else:
        print("Opcion invalida")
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


def stock_plataforma(plataforma):
    pass
def buscar_codigo(codigo):
    return codigo in juegos
def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):
    pass
def eliminar_juego(codigo):
    pass
def actualizar():
    pass
def leer_opcion():
    pass
print("bienvenido")
try:
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego ")
    print("5. Eliminar juego")
    print("6. Salir")
    op = input("ingrese la opcion deseada: ")
    if op == "1":
        stock_plataforma()
    elif op == "2":
        pass
    elif op == "3":
        pass
    elif op == "4":
        pass
    elif op == "5":
        pass
    elif op == "6":

        pass
    else:
        print("opcion invalida")
except ValueError:
    print("opcion invalida")

import auth

menu = 0 # Opciones del menu
exit # Validacion del menu

# El import es conceptual... Separar el menu de login y el menu del resturante, y no aceder al de resturante si el de login es false.

try:
    auth 
    exit == False
except:
    exit = True

# Datos de resturantes

metodosPago = ["EFECTIVO", "TARJETA", "TRANSFERENCIA"]
estadosPedido = ["ENTREGADO", "PENDIENTE"]

ventasRestaurante = [
    {"idVenta": 1, "nombreCliente": "Ana", "numeroMesa": 1, "platoPrincipal": "Pizza", "valorConsumo": 32000, "metodoPago": metodosPago[0], "estadoPedido": estadosPedido[0]},
    {"idVenta": 2, "nombreCliente": "Luis", "numeroMesa": 4, "platoPrincipal": "Hamburguesa", "valorConsumo": 25000, "metodoPago": metodosPago[1], "estadoPedido": estadosPedido[0]},
    {"idVenta": 3, "nombreCliente": "Camila", "numeroMesa": 2, "platoPrincipal": "Pasta", "valorConsumo": 28000, "metodoPago": metodosPago[2], "estadoPedido": estadosPedido[1]},
    {"idVenta": 4, "nombreCliente": "Carlos", "numeroMesa": 6, "platoPrincipal": "Sushi", "valorConsumo": 45000, "metodoPago": metodosPago[1], "estadoPedido": estadosPedido[0]},
    {"idVenta": 5, "nombreCliente": "Maria", "numeroMesa": 3, "platoPrincipal": "Ensalada", "valorConsumo": 20000, "metodoPago": metodosPago[0], "estadoPedido": estadosPedido[1]},
    {"idVenta": 6, "nombreCliente": "Jorge", "numeroMesa": 5, "platoPrincipal": "Tacos", "valorConsumo": 26000, "metodoPago": metodosPago[2], "estadoPedido": estadosPedido[0]},
    {"idVenta": 7, "nombreCliente": "Laura", "numeroMesa": 7, "platoPrincipal": "Pollo Asado", "valorConsumo": 34000, "metodoPago": metodosPago[0], "estadoPedido": estadosPedido[0]},
    {"idVenta": 8, "nombreCliente": "Andres", "numeroMesa": 8, "platoPrincipal": "Ramen", "valorConsumo": 39000, "metodoPago": metodosPago[1], "estadoPedido": estadosPedido[1]},
    {"idVenta": 9, "nombreCliente": "Sofia", "numeroMesa": 9, "platoPrincipal": "Bandeja Paisa", "valorConsumo": 36000, "metodoPago": metodosPago[0], "estadoPedido": estadosPedido[0]},
    {"idVenta": 10, "nombreCliente": "Mateo", "numeroMesa": 10, "platoPrincipal": "Lasaña", "valorConsumo": 31000, "metodoPago": metodosPago[2], "estadoPedido": estadosPedido[1]}
]

menu = 0

while menu != 6:
    print("\n=== MENU RESTAURANTE ===")
    print("1. Mostrar ventas")
    print("2. Ordenar ventas")
    print("3. Buscar venta")
    print("4. Eliminar venta")
    print("5. Agregar venta")
    print("6. Salir")

    menu = int(input("Elige una opcion: "))

    if menu == 1:
        mostrarVentas(ventasRestaurante)
    elif menu == 2:
        ordenarVentas(ventasRestaurante)
    elif menu == 3:
        idBuscar = int(input("ID a buscar: "))
        buscarVenta(ventasRestaurante, idBuscar)
    elif menu == 4:
        idEliminar = int(input("ID a eliminar: "))
        eliminarVenta(ventasRestaurante, idEliminar)
    elif menu == 5:
        idVenta = int(input("ID: "))
        nombreCliente = input("Nombre: ")
        numeroMesa = int(input("Mesa: "))
        platoPrincipal = input("Plato: ")
        valorConsumo = int(input("Valor: "))
        metodoPago = input("Metodo de pago (EFECTIVO/TARJETA/TRANSFERENCIA): ")
        estadoPedido = input("Estado (ENTREGADO/PENDIENTE): ")
        agregarVenta(ventasRestaurante, idVenta, nombreCliente, numeroMesa, platoPrincipal, valorConsumo, metodoPago, estadoPedido)
    elif menu == 6:
        print("Saliendo...")
    else:
        print("Opcion no valida")


def mostrarVentas(dicDeVentas):

    print("=== LISTA DE VENTAS ===")

    for venta in dicDeVentas:
        print(
            "ID:", venta["idVenta"], "|",
            "Cliente:", venta["nombreCliente"], "|",
            "Mesa:", venta["numeroMesa"], "|",
            "Plato:", venta["platoPrincipal"], "|",
            "Valor:", venta["valorConsumo"], "|",
            "Pago:", venta["metodoPago"], "|",
            "Estado:", venta["estadoPedido"]
        )

# Saca los precios
def obtenerValor(valorDeConsumo):
    return valorDeConsumo["valorConsumo"]

# Los ordena
def ordenarVentas(dicDeVentas):
    ventasMenorAMayor = sorted(dicDeVentas, key=obtenerValor, reverse=True)
    for dicDeVentas in ventasMenorAMayor:
        print(
            "ID:", dicDeVentas["idVenta"], "|",
            "Cliente:", dicDeVentas["nombreCliente"], "|",
            "Mesa:", dicDeVentas["numeroMesa"], "|",
            "Plato:", dicDeVentas["platoPrincipal"], "|",
            "Valor:", dicDeVentas["valorConsumo"], "|",
            "Pago:", dicDeVentas["metodoPago"], "|",
            "Estado:", dicDeVentas["estadoPedido"]
        )

def buscarVenta(dicDeVentas, ventaABuscarPorID):
    for venta in dicDeVentas:
        if venta["idVenta"] == ventaABuscarPorID:
            print(
                "ID:", venta["idVenta"], "|",
                "Cliente:", venta["nombreCliente"], "|",
                "Mesa:", venta["numeroMesa"], "|",
                "Plato:", venta["platoPrincipal"], "|",
                "Valor:", venta["valorConsumo"], "|",
                "Pago:", venta["metodoPago"], "|",
                "Estado:", venta["estadoPedido"]
            )
            return
        else:
            return print("Venta no encotrada")

def eliminarVenta(dicDeVentas, ventaAEliminarPorID):
    for venta in dicDeVentas:
        if venta["idVenta"] == ventaAEliminarPorID:
            dicDeVentas.remove(venta)
            print("Venta eliminada")
            return
        else:
            return print("Venta no encontrada")

def agregarVenta(ventas, idVenta, nombreCliente, numeroMesa, platoPrincipal, valorConsumo, metodoPago, estadoPedido):
    while True:
        idExiste = False
        for venta in ventas:
            if venta["idVenta"] == idVenta:
                idExiste = True
        
        if idExiste:
            print("El ID ya existe, ingresa otro ID")
            idVenta = int(input("Nuevo ID: "))
        else:
            break

    nuevaVenta = {
        "idVenta": idVenta,
        "nombreCliente": nombreCliente,
        "numeroMesa": numeroMesa,
        "platoPrincipal": platoPrincipal,
        "valorConsumo": valorConsumo,
        "metodoPago": metodoPago,
        "estadoPedido": estadoPedido
    }
    ventas.append(nuevaVenta)
    print("Venta agregada")
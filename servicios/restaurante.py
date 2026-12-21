from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.lista_productos = []
        self.lista_clientes = []

    def agregar_producto(self, producto):
        self.lista_productos.append(producto)

    def agregar_cliente(self, cliente):
        self.lista_clientes.append(cliente)

    def mostrar_menu(self):
        print("\n--- Menú del Restaurante ---")
        for p in self.lista_productos:
            print(p)

    def mostrar_clientes(self):
        print("\n--- Clientes Registrados ---")
        for c in self.lista_clientes:
            print(c)

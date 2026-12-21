from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

mi_restaurante = Restaurante("Mi Restaurante Favorito")

p1 = Producto("Arroz con Pollo", 7.50, "Plato fuerte")
p2 = Producto("Refresco", 1.50, "Bebida")

mi_restaurante.agregar_producto(p1)
mi_restaurante.agregar_producto(p2)

c1 = Cliente("Ana García", "0981234567")
c2 = Cliente("Luis Torres", "0997654321")

mi_restaurante.agregar_cliente(c1)
mi_restaurante.agregar_cliente(c2)

mi_restaurante.mostrar_menu()
mi_restaurante.mostrar_clientes()

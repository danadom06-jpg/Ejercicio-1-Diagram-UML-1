from Cine import *

per1 = Persona(1, "Ana", "ana@email.com", "123")
per1.loing()
per1.logout()
per1.actualizardatos(1, "Ana", "ana.updated@email.com", "123456789")
admin1 = Empleado(1, "Carlos", "carlos@email.com", "123456", 
                     "EMP01", "admin", "9am-5pm")
admin2 = Empleado(2, "Ana", "ana@email.com", "123457", 
                     "EMP02", "taquillero", "10am-6pm")
admin1.loing()
admin1.marcar_entrada()
admin2.loing()
admin2.marcar_entrada()
pelicula1 = Pelicula(1, "Interstellar", 169, "Ciencia ficción", "B")

admin1.agregar_pelicula(pelicula1)

sala1 = Sala(1, "Sala IMAX", "Primer piso", "IMAX", 60, VIP=True)
sala2 = Sala(2, "Sala 3D", "Segundo piso", "3D", 50)
funcion1 = Funcion(1, pelicula1, sala1, "2024-07-01 19:00", "2024-07-01 22:00")
admin1.agregar_funcion(funcion1)
print(funcion1.obtener_detalles_funcion())

print("Asientos disponibles:", funcion1.calcular_asientos_libres())

promocion1 = Promocion(1, "Descuento 20%", "20% de descuento en entradas", ["Lunes", "Martes"], 20)

admin1.agregar_promocion(promocion1)
print(promocion1.obtener_detalles_promocion())

reserva1 = Reserva(1, per1, funcion1, ["A1", "A2", "A3"])
per1.crear_reserva(reserva1)
reserva1.confirmar_pago()
reserva1.generar_ticket()


zona_snacks = ZonaComida(2, "Zona Snacks", "Planta baja")
palomitas = Producto("Palomitas", 80)
zona_snacks.agregar_producto(palomitas, 10)
zona_snacks.vender_producto("Palomitas")
zona_snacks.actualizar_inventario("Palomitas", 20)

sala1.verificar_disponibilidad()
sala1.limpiar_espacio()
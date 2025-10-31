# haga un algoritmo que calcule el total a pagar por un cliente en cuya tienda se aplica el 5% de descuento 
# sobre el total de la compra, ademas se le aplica un abono de regalo equivalente al 10% de su compra para ser redimido en una proxima compra. 
# Al final la factura debe mostrar el nombre del cliente, la identificacion del cliente , 
# el total a cancelar por descuento, el total a cancelar sin descuento, de cuanto($) fue el descuento, y el total de abono de regalo,
# la factura cierra con un mensaje final invitando al cliente a que vuelva pronto al almacen..... 


class Cliente:
    def __init__(self, nombre, identificacion):
        self.nombre = nombre
        self.identificacion = identificacion

class Factura:
    DESCUENTO = 0.05
    ABONO_REGALO = 0.10

    def __init__(self, cliente, total_compra):
        self.cliente = cliente
        self.total_compra = total_compra

    def calcular_total_con_descuento(self):
        return self.total_compra * (1 - Factura.DESCUENTO)

    def calcular_monto_descuento(self):
        return self.total_compra * Factura.DESCUENTO

    def calcular_abono_regalo(self):
        return self.total_compra * Factura.ABONO_REGALO

    def imprimir_factura(self):
        total_con_descuento = self.calcular_total_con_descuento()
        monto_descuento = self.calcular_monto_descuento()
        abono_regalo = self.calcular_abono_regalo()

        self.mostrar_detalles_factura(total_con_descuento, monto_descuento, abono_regalo)

    def mostrar_detalles_factura(self, total_con_descuento, monto_descuento, abono_regalo):
        print("----- FACTURA -----")
        print(f"Nombre del Cliente: {self.cliente.nombre}")
        print(f"Identificación del Cliente: {self.cliente.identificacion}")
        print(f"Total sin descuento: ${self.total_compra:.2f}")
        print(f"Descuento aplicado (5%): -${monto_descuento:.2f}")
        print(f"Total a cancelar con descuento: ${total_con_descuento:.2f}")
        print(f"Abono de regalo para la próxima compra (10%): ${abono_regalo:.2f}")
        print("--------------------")
        print("¡Gracias por su compra! ¡Vuelva pronto!")

def solicitar_datos_cliente():
    nombre = input("Ingrese el nombre del cliente: ")
    identificacion = input("Ingrese la identificación del cliente: ")
    return Cliente(nombre, identificacion)

def solicitar_total_compra():
    while True:
        try:
            return float(input("Ingrese el total de la compra: $"))
        except ValueError:
            print("Error: Debe ingresar un valor numérico válido.")

def main():
    cliente = solicitar_datos_cliente()
    total_compra = solicitar_total_compra()
    factura = Factura(cliente, total_compra)
    factura.imprimir_factura()

if __name__ == "__main__":
    main()

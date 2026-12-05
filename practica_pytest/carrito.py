class Carrito:
    def __init__(self):
        self.items = {}

    def agregar(self, nombre, precio, cantidad=1):
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que cero.")
        _, actual = self.items.get(nombre, (precio, 0))
        self.items[nombre] = (precio, actual + cantidad)

    def quitar(self, nombre):
        self.items.pop(nombre, None)

    def total(self):
        return sum(precio * cantidad for precio, cantidad in self.items.values())

    def unidades(self):
        return sum(cantidad for _, cantidad in self.items.values())
from modelos.vehiculo import Vehiculo


class GarajeServicio:
    def __init__(self):
        self.vehiculos = []

    def agregar_vehiculo(self, placa, marca, propietario):
        vehiculo = Vehiculo(placa, marca, propietario)
        self.vehiculos.append(vehiculo)

    def obtener_vehiculos(self):
        return self.vehiculos
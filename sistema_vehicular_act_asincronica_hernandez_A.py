from datetime import datetime
#  Clase de Composición: Motor
class Motor:
    def __init__(self, tipo, potencia):
        # Atributos privados
        self._tipo = tipo
        self._potencia = potencia
        print(f" Motor ensamblado: {self._tipo}")
    # Encapsulamiento con @property y @setter
    @property
    def tipo(self):
        return self._tipo
    @tipo.setter
    def tipo(self, nuevo_tipo):
        self._tipo = nuevo_tipo
    @property
    def potencia(self):
        return self._potencia
    @potencia.setter
    def potencia(self, nueva_potencia):
        if nueva_potencia > 0:
            self._potencia = nueva_potencia
        else:
            print("error,La potencia debe ser positiva.")
    # Comportamiento 1
    def encender_motor(self):
        return f"Motor ({self.tipo}) encendido con {self.potencia} HP."
    # Comportamiento 2
    def detener_motor(self):
        return f"Motor detenido"
    def __str__(self):
        return f"Motor: {self._tipo}, {self._potencia} HP"
# Superclase: Vehiculo
class Vehiculo:
    def __init__(self, marca, modelo, anio, motor: Motor):
        self._marca = marca
        self._modelo = modelo
        self._anio = anio
        self._motor = motor
        self._encendido = False
    # Getters y Setters
    @property
    def marca(self):
        return self._marca
    @marca.setter
    def marca(self, m):
        self._marca = m
    @property
    def modelo(self):
        return self._modelo
    @modelo.setter
    def modelo(self, m):
        self._modelo = m
    @property
    def anio(self):
        return self._anio
    @anio.setter
    def anio(self, a):
        self._anio = a
    @property
    def motor(self):
        return self._motor  # Getter para acceder al motor
    # Comportamiento 1
    def encender(self):
        if not self._encendido:
            print(f"[{self._modelo}] vehiculo encendido")
            print(f"  -> {self._motor.encender_motor()}")  # Uso la composición
            self._encendido = True
        else:
            print(f"[{self._modelo}]  estaba encendido")
    # Comportamiento 2
    def apagar(self):
        if self._encendido:
            print(f"[{self._modelo}] vehiculo apagado")
            print(f"  -> {self._motor.detener_motor()}")  # Uso la composición
            self._encendido = False
        else:
            print(f"[{self._modelo}] Ya estaba apagado.")
    # Implementación de str()
    def __str__(self):
        estado = "Listo" if self._encendido else "Parado"
        return f"VEHÍCULO , Marca: {self._marca}, Modelo: {self._modelo}, Año: {self._anio}, Estado: {estado}, Motor: ({str(self._motor)})"
#  Clase Hija 1: Automovil
class Automovil(Vehiculo):
    def __init__(self, marca, modelo, anio, motor, puertas):
        super().__init__(marca, modelo, anio, motor)  # Inicializa Vehiculo y Motor
        self._puertas = puertas
    # Getter y Setter para puertas
    @property
    def puertas(self): return self._puertas
    @puertas.setter
    def puertas(self, p): self._puertas = p
    # Comportamiento 1
    def abrir_maletero(self):
        return f"Maletero del {self.modelo} abierto"
    # Comportamiento 2
    def tocar_claxon(self):
        return f"Claxon sonando."
    # Sobrescritura de str() usando super()
    def __str__(self):
        # Llama a la versión de la superclase y añade la información de puertas
        info_base = super().__str__()
        return f"AUTOMÓVIL - {info_base.replace('VEHÍCULO ', '')}, Puertas: {self._puertas}"
#  Clase Hija 2: Motocicleta
class Motocicleta(Vehiculo):
    def __init__(self, marca, modelo, anio, motor, cilindraje):
        super().__init__(marca, modelo, anio, motor)  # Inicializa Vehiculo y Motor
        self._cilindraje = cilindraje
    # Getter y Setter para cilindraje
    @property
    def cilindraje(self): return self._cilindraje
    @cilindraje.setter
    def cilindraje(self, c): self._cilindraje = c
    # Comportamiento 1
    def hacer_caballito(self):
        if self._encendido:
            return f" La moto de {self._cilindraje}cc está brincancdo."
        return "Primero enciende la moto para brincar."
    # Comportamiento 2
    def usar_patada_arranque(self):
        return f"Usando la patada de arranque para {self.modelo}"
    # Sobrescritura de str() usando super()
    def __str__(self):
        # Llama a la versión de la superclase y añade la información de cilindraje
        info_base = super().__str__()
        return f"MOTOCICLETA  {info_base.replace('VEHÍCULO ', '')}, Cilindraje: {self._cilindraje}cc"
#  Demostración
if __name__ == "__main__":
    # --- 1. Motores (Composición) ---
    m_electrico = Motor("Eléctrico", 150)
    m_gasolina_v6 = Motor("Gasolina V6", 300)
    m_moto_sport = Motor("Cuatro Tiempos", 50)
    m_moto_clasica = Motor("Dos Tiempos", 12)
    print("\n")
    # 2 Automóviles
    a1 = Automovil("BMW", "i3", 2021, m_electrico, 4)
    a2 = Automovil("Audi", "k8", 2019, m_gasolina_v6, 4)
    # 2 Motocicletas
    m1 = Motocicleta("Kawasaki", "Ninja 400", 2024, m_moto_sport, 400)
    m2 = Motocicleta("Royal Enfield", "Classic 30", 2018, m_moto_clasica, 350)
    # --- 3. Pruebas de Comportamiento y Encapsulamiento
    print(" Probando Comportamiento y Encapsulamiento ")
    # Prueba Automóvil
    a1.encender()  # Comportamiento heredado (Vehiculo)
    print(a1.abrir_maletero())  # Comportamiento propio (Automovil)
    a1.puertas = 5  # Setter (Encapsulamiento propio)
    a1.motor.potencia = 160  # Setter (Encapsulamiento de Composición)
    # Prueba Motocicleta
    print(m1.hacer_caballito())  # Falla porque está apagada
    m1.encender()  # Comportamiento heredado (Vehiculo)
    print(m1.hacer_caballito())  # Comportamiento propio (Motocicleta)
    m1.cilindraje = 450  # Setter (Encapsulamiento propio)
    m1.apagar()  # Comportamiento heredado (Vehiculo)
    print(m2.usar_patada_arranque())  # Comportamiento propio (Motocicleta)
    print("\n 4. Impresión Final (Polimorfismo con __str__)")
    # Impresión de objetos, llamando a los __str__ sobrescritos:
    print("\n[Resumen A1]")
    print(a1)
    print("\n[Resumen A2]")
    a2.encender()
    print(a2)
    print("\n[Resumen M1]")
    print(m1)
    print("\n[Resumen M2]")
    print(m2)
    a2.apagar()

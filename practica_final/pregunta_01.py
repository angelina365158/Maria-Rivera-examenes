"""Primera parte clase persona"""

class Persona:
    #Clase base que representa a una persona
    def __init__(self, nombre, edad, nacionalidad="peruana", saldo=0.0):
        #Inicializa una nueva persona
        self.nombre = nombre
        self.edad = edad
        self.nacionalidad = nacionalidad
        self.saldo = saldo

    def actualizar_nombre(self, nombre):
        #Actualiza el nombre de la persona
        self.nombre = nombre

    def actualizar_edad(self, edad):
        #Actualiza la edad de la persona con validación
        if edad > 0:
            self.edad = edad
        else:
            print("La edad debe ser mayor que 0")

    def cumplir_anios(self):
        #Incrementa la edad en 1 año
        self.edad += 1

    def mostrar_saldo(self):
        #Muestra el saldo actual de la persona
        print(f"Saldo actual de {self.nombre}: S/{self.saldo:.2f}")

    def transferir(self, destino, monto):
        #Transfiere dinero a otra persona si puede
        if self.saldo >= monto:
            self.saldo -= monto
            destino.saldo += monto
            print(f"Transferencia exitosa: S/. {monto:.2f} de "
                  f"{self.nombre} a {destino.nombre}")
            return True
        else:
            print("Saldo insuficiente")
            return False

"""Segunda parte clase que hereda"""

class Empleado(Persona):
    #Clase que representa a un empleado, hereda de Persona
    def __init__(self, nombre, edad, sueldo, nacionalidad="peruana", saldo=0.0):
        #Inicializa un nuevo empleado
        super().__init__(nombre, edad, nacionalidad, saldo)
        self.sueldo = sueldo

    def aumento_sueldo(self, porcentaje=0.30):
        #Aplica un aumento porcentual al sueldo
        self.sueldo += self.sueldo * porcentaje
        print(f"Sueldo de {self.nombre} incrementado a: S/{self.sueldo:.2f}")

    def prediccion(self, anio_objetivo, edad_param=None):
        #Predice la edad en un año objetivo
        if edad_param is not None and edad_param < self.edad:
            print("No es posible realizar la operación")
            return None

        anio_actual = 2025
        diferencia = anio_objetivo - anio_actual
        edad_futura = self.edad + diferencia
        print(f"En el año {anio_objetivo} tendrá {edad_futura} años.")


"""Aplicacion"""
if __name__ == "__main__":
    #Crear dos empleados
    empleado1 = Empleado("Raquel", 28, 2500.0, saldo=1000.0)
    empleado2 = Empleado("Carlos", 35, 3000.0, saldo=500.0)

    print("\n- AUMENTO DE SUELDO -")
    empleado1.aumento_sueldo()
    empleado1.aumento_sueldo()
    empleado2.aumento_sueldo()

    print("\n- SALDOS INICIALES -")
    empleado1.mostrar_saldo()
    empleado2.mostrar_saldo()

    print("\n- TRANSFERENCIA EXITOSA -")
    empleado1.transferir(empleado2, 400)
    empleado1.mostrar_saldo()
    empleado2.mostrar_saldo()

    print("\n- TRANSFERENCIA CON SALDO INSUFICIENTE -")
    empleado2.transferir(empleado1, 1500)

    print("\n- PREDICCIONES DE EDAD -")
    empleado1.prediccion(2030)
    empleado2.prediccion(2030, edad_param=20)  #Inválido
    empleado2.prediccion(2030, edad_param=40)
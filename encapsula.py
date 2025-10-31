class Persona:
    def __init__(self, nombre, apellido):
        self.nombre = nombre
        self.apellido = apellido

    
    
    def get_nombre(self):
        return self._nombre
    
    def get_apellido(self):
        return self._apellido

    def set_nombre(self, new_nombre):
         self._nombre = new_nombre

    def set_apellido(self, new_apellido):
            self._apellido = new_apellido
    

persona1 = Persona('Juan')
persona2 = Persona("pepe")

apellido = persona2.get_apellido()
print(apellido)


persona1.set_nombre("Pepito")

apellido = persona2.set_apellido("Perez")
print(apellido)


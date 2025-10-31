class Personaje:
    def __init__(self, nombre, fuerza,velocidad):
        self.nombre = nombre
        self.fuerza = fuerza
        self.velocidad = velocidad

    def __repr__(self):
        return f"{self.nombre} (fuerza: {self.fuerza}, velocidad: {self.velocidad})"
        
    def __add__(self, otro):
        nueva_nombre = self.nombre + " & " + otro.nombre
        nueva_fuerza = ((self.fuerza + otro.fuerza)/ 2)** 2
        nueva_velocidad = ((self.velocidad + otro.velocidad)/ 2)** 2
        return Personaje(nueva_nombre, nueva_fuerza, nueva_velocidad)
    
jhan = Personaje("Jhan", 90, 70)
pepito = Personaje("Pepito", 85, 75)
gogueta = jhan + pepito

print(gogueta)
print(gogueta.nombre, gogueta.fuerza, gogueta.velocidad)
class AnimalTerrestre:
    def __init__(self, nombre, edad, peso):
        self.__nombre = nombre
        self.__edad = edad
        self.__peso = peso

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, nuevo_nombre):
        self.__nombre = nuevo_nombre

    @property
    def edad(self):
        return self.__edad

    @edad.setter
    def edad(self, nueva_edad):
        self.__edad = nueva_edad

    @property
    def peso(self):
        return self.__peso

    @peso.setter
    def peso(self, nuevo_peso):
        self.__peso = nuevo_peso

    def saluda(self):
        print(f"Soy un animal terrestre llamado {self.__nombre} y tengo {self.__edad} años.")

    def __str__(self):    
        return f"nombre={self.nombre}, edad={self.edad}, peso={self.peso}"

    def __lt__(self, otro):# se llama solo ocn a1 < a2
        return self.edad < otro.edad

    def __add__(self, otro):# a+a
        nuevo_nombre=print(f"{self.nombre}-{otro.nombre}")
        nueva_edad= (self.edad+otro.edad)/2
        if self.peso and otro.peso is not None:
            nuevo_peso = self.peso + otro.peso
        else:
            nuevo_peso = None
        return AnimalTerrestre(nuevo_nombre, nueva_edad, nuevo_peso)

class Mamifero(AnimalTerrestre):
    def __init__(self, nombre, edad, peso, gestacion_dias):
        super().__init__(nombre, edad, peso)
        self.__gestacion_dias = gestacion_dias

    @property
    def gestacion_dias(self):
        return self.__gestacion_dias

    @gestacion_dias.setter
    def gestacion_dias(self, nuevos_dias):
        self.__gestacion_dias = nuevos_dias

    def saluda(self):
        super().saluda()
        print(f"y mi gestación dura {self.__gestacion_dias} días.")


class Ave(AnimalTerrestre):
    def __init__(self, nombre, edad, peso, puede_volar):
        super().__init__(nombre, edad, peso)
        self.__puede_volar = puede_volar

    @property
    def puede_volar(self):
        return self.__puede_volar

    @puede_volar.setter
    def puede_volar(self, nuevo_valor):
        self.__puede_volar = nuevo_valor

    def saluda(self):
        print(f"Soy un ave llamado {self.nombre} y tengo {self.edad} años")#NO self.__nombre, hay qeu llamar al getter
        if (self.__puede_volar):
            print(f"y sí puedo volar.")
        else:    
            print(f"y no puedo volar.")

def main():
    a1 = AnimalTerrestre("Kuma", 5, 120)#nombre, edad, peso
    a2 = AnimalTerrestre("Kuma", 5, 120)#nombre, edad, peso
    m1 = Mamifero("Kuma", 5, 120, 240)#nombre, edad, peso, gestacion_dias
    av1 = Ave("ave", 2, 1.5, False)# nombre, edad, peso, puede_volar

    print(a1)
    print(a1 < m1)
    print(a1+a2)

    


if __name__ == "__main__":
    main()

def crear_animales():
    a1 = AnimalTerrestre("Kuma", 5, 120)
    a2 = AnimalTerrestre("Kuma", 5, 120)
    m1 = Mamifero("Kuma", 5, 120, 240)
    av1 = Ave("ave", 2, 1.5, False)

    return [a1, a2, m1, av1]    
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
    m1 = Mamifero("Kuma", 5, 120, 240)#nombre, edad, peso, gestacion_dias
    av1 = Ave("ave", 2, 1.5, False)# nombre, edad, peso, puede_volar

    lista=[a1,m1,av1]

    for animal in lista:
        animal.saluda()
        print("---")

    


if __name__ == "__main__":
    main()

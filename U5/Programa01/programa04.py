class Animal:
    numero_animales = 0
    def __init__(self, nombre, especie, edad, id_chip, peso):
        self.nombre = nombre
        self.especie=especie
        self.edad = edad
        self.__id_chip = id_chip
        self.__peso = peso

        Animal.numero_animales += 1#Cada vez que se ejecuta el constructor __init__

    @property
    def id_chip(self):
        return self.__id_chip   
    @id_chip.setter
    def id_chip(self, nuevo_id):
        if type(nuevo_id) != str:#o: if not isinstance(nuevo_id, str):
            raise TypeError("Tipo erróneo")
        if nuevo_id.strip()=='':
            raise ValueError("Está vacio")
        self.__id_chip=nuevo_id

    @property
    def peso(self):
        return self.__peso   
    @peso.setter
    def peso(self, nuevo_peso):
        self.__peso=nuevo_peso 


    
    @classmethod
    def contar_animales(cls):
        return cls.numero_animales

    @staticmethod
    def es_mayor_de_edad(edad):
        """Devuelve True si el animal se considera adulto (≥ 2años)."""
        return edad >= 2


def main():
    a1 = Animal("Kuma","tigre",15, 111, 200)
    a2 = Animal("Nube","gato",2, 222, 15)

    print(Animal.contar_animales())
    print(Animal.es_mayor_de_edad(3))
   

if __name__ == "__main__":
    main()
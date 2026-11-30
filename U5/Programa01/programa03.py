class Animal:
    def __init__(self, nombre, especie, edad, id_chip, peso):
        self.nombre = nombre
        self.especie=especie
        self.edad = edad
        self.__id_chip = id_chip
        self.__peso = peso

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

    @peso.deleter
    def peso(self):
        del self._peso


def main():
    a1 = Animal("Kuma","tigre",15, 111, 200)
    print(a1.peso())

    a1.set_id_chip(100)
    print(a1.peso())

    del a1.peso
    print(a1.peso())

if __name__ == "__main__":
    main()
class Animal:
    def __init__(self, nombre, especie, edad, id_chip):
        self.nombre = nombre
        self.especie=especie
        self.edad = edad
        self.__id_chip = id_chip


    def get_id_chip(self):
        return self.__id_chip   
   
    def set_id_chip(self, nuevo_id):
        if type(nuevo_id) != str:#o: if not isinstance(nuevo_id, str):
            raise TypeError("Tipo erróneo")
        if nuevo_id.strip()=='':
            raise ValueError("Está vacio")
        self.__id_chip=nuevo_id



def main():
    a1 = Animal("Kuma","tigre",15, 111)
    print(a1.get_id_chip())

    a1.set_id_chip("ABC123")
    print(a1.get_id_chip())

    try:
        a1.set_id_chip(123)
    except TypeError as e:
        print(e)

    try:
        a1.set_id_chip("")
    except ValueError as e:
        print(e)


if __name__ == "__main__":
    main()
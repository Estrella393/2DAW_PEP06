from abc import ABC, abstractmethod

class AnimalMarino(ABC):
    def __init__(self, nombre):
        self.__nombre = nombre

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, nuevo_nombre):
        self.__nombre = nuevo_nombre

    @abstractmethod
    def sonido(self):
        pass    

    @abstractmethod
    def saluda(self):
        pass 

class Delfin(AnimalMarino):

    def __init__(self, nombre):
        self.__nombre = nombre

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, nuevo_nombre):
        self.__nombre= nuevo_nombre

    def sonido(self):
        print("Clicks y silbidos")    

    def saluda(self):
        print(f"Soy un delfín llamado {self.nombre}.")  

class Tiburon(AnimalMarino):

    def __init__(self, nombre):
        self.__nombre = nombre

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, nuevo_nombre):
        self.__nombre= nuevo_nombre

    def sonido(self):
        print("No tiene un sonido audible característico")    

    def saluda(self):
        print(f"Soy un tiburón llamado {self.nombre}.")                 

def main():
    t1=Tiburon("t1")
    t2=Tiburon("t2")
    d1=Delfin("d1")
    d2=Delfin("d2")

    lista=[t1,t2,d1,d2]

    for animal in lista:
        animal.saluda()
        print("---")

    


if __name__ == "__main__":
    main()
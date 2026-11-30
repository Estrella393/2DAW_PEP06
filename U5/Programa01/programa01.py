
class Animal:
    def __init__(self, nombre, especie, edad):
        self.__nombre = nombre
        self.__especie=especie;
        self.__edad = edad

    @property
    def nombre(self):
        return self.__nombre
    @property
    def especie(self):
        return self.__especie
    @property
    def edad(self):
        return self.__edad

    @nombre.setter
    def nombre(self, nuevo_nombre):
        self.__nombre = nuevo_nombre 
    @especie.setter
    def especie(self, nueva_especie):
        self.__edad = nueva_especie
    @edad.setter
    def edad(self, nueva_edad):
        self.__edad = nueva_edad    

    def saluda(self):
        print(f"Soy un {self.__especie} llamado {self.__nombre} y tengo {self.__edad} años.")

    def cumplir_anios(self):
        self.__edad+=1#NO =+

def main():
    a1=Animal('Luna','perro', 10)
    a2=Animal('Thor','gato', 5)

    a1.saluda()
    a2.saluda()

    a1.cumplir_anios()
    a2.cumplir_anios()

    a1.nombre='Nube'

    a1.saluda()


main()

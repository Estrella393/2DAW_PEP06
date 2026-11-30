
class Animal:
    def __init__(self, nombre, especie, edad):
        self._nombre = nombre
        self.__especie=especie;
        self._edad = edad

    @property
    def nombre(self):
        return self._nombre
    @property
    def especie(self):
        return self._especie
    @property
    def edad(self):
        return self._edad

    @nombre.setter
    def nombre(self, nuevo_nombre):
        self._nombre = nuevo_nombre 
    @edad.setter
    def especie(self, nueva_especie):
        self._edad = nueva_especie
    @edad.setter
    def edad(self, nueva_edad):
        self._edad = nueva_edad    

    def saluda(self):
        print(f"Soy un {self.__especie}llamado {self._nombre} y tengo {self._edad} años.")

    def cumplir_anios(self):
        self.__edad=+1

    def main():
        a1=Animal('perro','mamífero', 10)
        a2=Animal('gato','mamífero', 5)

        a1.saluda()
        a2.saluda()

        a1.cumplir_anios()
        a2.cumplir_anios()

        a1.nombre='caballo'

        a1.saluda()



    #main()

import programa04

class Manada:
    def __init__(self, lista_animales):
        self.__lista_animales = lista_animales
        self.cont=0

    def añadir(self, animal):
        self.__lista_animales.append(animal)

    
    def __iter__(self):
        return self #devolver el obketo, no return self.cont

    def __next__(self):
        if self.cont<len(self.__lista_animales):
            resultado=self.__lista_animales[self.cont]#lo guardo, despues aumento
            self.cont+=1
            return resultado
        else:
            return "No hay"

def main():
    m=Manada([])#el constructor 

    animales = programa04.crear_animales()
    m.añadir(animales[0])
    m.añadir(animales[1])

    for animal in m:
        print(animal)


if __name__ == "__main__":
    main()            
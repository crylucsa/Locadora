from .item import Item

class Filme(Item):
    def __init__(self, codigo: int = 0, titulo: str = "", genero: str = "", duracao: int | str = 0, autor: str = ""):
        super().__init__(codigo, titulo)
        self.__genero = genero
        self.__duracao = duracao
        self.__autor = autor  # opcional, compatibilidade com buscas por autor

    def getGenero(self):
        return self.__genero

    def setGenero(self, genero):
        self.__genero = genero
        return self.__genero

    def getDuracao(self):
        return self.__duracao

    def setDuracao(self, duracao):
        self.__duracao = duracao
        return self.__duracao

    # compatibilidade com código que usa getAutor / setAutor
    def getAutor(self):
        return self.__autor

    def setAutor(self, autor):
        self.__autor = autor
        return self.__autor
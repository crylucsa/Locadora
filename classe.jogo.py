from .item import Item

class Jogo(Item):
    def __init__(self, codigo: int = 0, titulo: str = "", plataforma: str = "", faixaEtaria: int | str = "", autor: str = ""):
        super().__init__(codigo, titulo)
        self.__plataforma = plataforma
        self.__faixaEtaria = faixaEtaria
        self.__autor = autor  # opcional

    def getPlataforma(self):
        return self.__plataforma

    def setPlataforma(self, plataforma):
        self.__plataforma = plataforma
        return self.__plataforma

    def getFaixaEtaria(self):
        return self.__faixaEtaria

    def setFaixaEtaria(self, faixa):
        self.__faixaEtaria = faixa
        return self.__faixaEtaria

    def getAutor(self):
        return self.__autor

    def setAutor(self, autor):
        self.__autor = autor
        return self.__autor
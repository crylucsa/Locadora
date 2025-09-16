    class Item:
        def __init__(self, codigo: int = 0, titulo: str = ""):
            self.codigo = codigo
            self.__titulo = titulo
            self.__emprestado = False

        # compatibilidade com código existente (get/set)
        def getTitulo(self):
            return self.__titulo

        def setTitulo(self, titulo):
            self.__titulo = titulo
            return self.__titulo

        def getEmprestado(self):
            return self.__emprestado

        def setEmprestado(self, status: bool):
            self.__emprestado = bool(status)
            return self.__emprestado

        # API mais idiomática
        def alugar(self):
            self.__emprestado = True

        def devolver(self):
            self.__emprestado = False
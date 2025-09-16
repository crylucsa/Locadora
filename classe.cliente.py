from typing import List
from .item import Item

class Cliente:
    def __init__(self, nome: str, cpf: str):
        self.nome = nome
        self.cpf = cpf
        self.itensLocados: List[Item] = []

    def locar(self, item: Item):
        if hasattr(item, "getEmprestado") and not item.getEmprestado():
            item.setEmprestado(True)
            self.itensLocados.append(item)
            return True
        return False

    def devolver(self, item: Item):
        if item in self.itensLocados:
            if hasattr(item, "setEmprestado"):
                item.setEmprestado(False)
            self.itensLocados.remove(item)
            return True
        return False

    def listarItens(self):
        if not self.itensLocados:
            print("Nenhum item alugado.")
            return
        for it in self.itensLocados:
            titulo = it.getTitulo() if hasattr(it, "getTitulo") else getattr(it, "titulo", "")
            print(f"{titulo} (Código: {getattr(it, 'codigo', '')})")
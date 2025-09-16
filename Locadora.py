from typing import List, Optional
from .cliente import Cliente
from .item import Item

class Locadora:
    def __init__(self):
        self.clientes: List[Cliente] = []
        self.itens: List[dict] = []  # [{'id': int, 'obj': Item}, ...]

    def cadastrar_cliente(self, cliente: Cliente):
        self.clientes.append(cliente)

    def cadastrar_item(self, item: Item):
        next_id = max((e['id'] for e in self.itens), default=0) + 1
        self.itens.append({'id': next_id, 'obj': item})
        return next_id

    def listar_clientes(self):
        for c in self.clientes:
            print(f"{c.nome} - CPF: {c.cpf}")

    def listar_itens(self):
        for entry in self.itens:
            it = entry['obj']
            status = "Disponível" if hasattr(it, "getEmprestado") and not it.getEmprestado() else "Alugado"
            titulo = it.getTitulo() if hasattr(it, "getTitulo") else getattr(it, "titulo", "")
            print(f"ID: {entry['id']} | {titulo} - {status}")

    def buscar_por_id(self, id_busca: int) -> Optional[dict]:
        for entry in self.itens:
            if entry['id'] == id_busca:
                return entry
        return None     
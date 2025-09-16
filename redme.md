
---

## 🚀 Funcionalidades

- **Cadastro de clientes**  
- **Cadastro de itens (filmes e jogos)**  
- **Listagem de clientes e itens**  
- **Locação de itens por cliente**  
- **Devolução de itens**  
- **Controle de disponibilidade** (Disponível / Alugado)

---

## 📘 Classes Principais

### `Item`
- Representa um item genérico da locadora.  
- Possui título, código e estado de emprestado.  
- Métodos: `alugar()`, `devolver()`, `getTitulo()`, etc.

### `Filme (Item)`
- Herda de `Item`.  
- Tem atributos extras: gênero, duração, autor.  

### `Jogo (Item)`
- Herda de `Item`.  
- Atributos: plataforma, faixa etária, autor.  

### `Cliente`
- Representa um cliente da locadora.  
- Pode **locar** e **devolver** itens.  
- Armazena uma lista de itens locados.

### `Locadora`
- Gerencia os clientes e os itens cadastrados.  
- Métodos:  
  - `cadastrar_cliente()`  
  - `cadastrar_item()`  
  - `listar_clientes()`  
  - `listar_itens()`  
  - `buscar_por_id()`  

---

## 🖥️ Exemplo de Uso

```python
from cliente import Cliente
from filme import Filme
from jogo import Jogo
from locadora import Locadora

# Criando a locadora
loc = Locadora()

# Criando clientes
c1 = Cliente("Lucas", "123.456.789-00")
loc.cadastrar_cliente(c1)

# Criando itens
f1 = Filme(1, "Matrix", "Ficção", 136, "Wachowski")
j1 = Jogo(2, "Dark Souls", "PS4", 16, "FromSoftware")

# Cadastrando itens na locadora
id_f1 = loc.cadastrar_item(f1)
id_j1 = loc.cadastrar_item(j1)

# Listando itens
loc.listar_itens()

# Cliente alugando um item
c1.locar(f1)

# Listando novamente após locação
loc.listar_itens()

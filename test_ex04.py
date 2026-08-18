import pytest

class CarrinhoDeCompras:
    def __init__(self):
        self.itens = []

    def adicionar_item(self, item):
        self.itens.append(item)

    def remover_item(self, item):
        if item in self.itens:
            self.itens.remove(item)
        else:
            raise ValueError("Item não encontrado")

    def listar_itens(self):
        # Retorna a lista atual de itens
        return self.itens

def test_adicionar_item_carrinho():
    # Arrange:
    carrinho = CarrinhoDeCompras()
    item_teste = "Notebook"
    
    # Act:
    carrinho.adicionar_item(item_teste)
    
    # Assert:
    assert item_teste in carrinho.listar_itens()

def test_remover_item_carrinho():
    # Arrange: 
    carrinho = CarrinhoDeCompras()
    item_teste = "Smartphone"
    carrinho.adicionar_item(item_teste)
    
    # Act
    carrinho.remover_item(item_teste)
    
    # Assert:
    assert item_teste not in carrinho.listar_itens()

def test_remover_item_inexistente_gera_erro():
    # Arrange: 
    carrinho = CarrinhoDeCompras()
    item_inexistente = "Livro"
    
    # Assert Context
    with pytest.raises(ValueError) as exc_info:
        
        # Act:
        carrinho.remover_item(item_inexistente)
        
    # Assert Mensagem
    assert str(exc_info.value) == "Item não encontrado"
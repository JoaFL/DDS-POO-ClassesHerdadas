class Produto:
    def __init__(self, nome: str, preco: float):
        self.nome = nome
        self.preco = preco
    
class ProdutoDesconto(Produto):
    def aplicar_desconto(self, desconto: float):
        valor_desconto = self.preco * (desconto / 100)
        self.preco -= valor_desconto
        return self.preco


produto = ProdutoDesconto("Notebook", 2000)
preco_com_desconto = produto.aplicar_desconto(10)
print(preco_com_desconto)
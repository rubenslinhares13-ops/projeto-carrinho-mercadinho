from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import List


@dataclass
class Produto:
    nome: str
    preco: float
    quantidade: int = 1

    def subtotal(self) -> float:
        return self.preco * self.quantidade


class FreteStrategy(ABC):
    """Define uma forma de calcular o frete."""

    @abstractmethod
    def calcular(self, subtotal: float) -> float:
        pass

    @abstractmethod
    def descricao(self) -> str:
        pass


class FreteRetirada(FreteStrategy):
    def calcular(self, subtotal: float) -> float:
        return 0.0

    def descricao(self) -> str:
        return "Retirada no mercadinho"


class FreteFixo(FreteStrategy):
    def __init__(self, valor: float = 8.00):
        self.valor = valor

    def calcular(self, subtotal: float) -> float:
        return self.valor

    def descricao(self) -> str:
        return f"Entrega com frete fixo (R$ {self.valor:.2f})"


class FretePorValor(FreteStrategy):
    """Entrega grátis a partir de um valor mínimo; caso contrário, cobra taxa fixa."""

    def __init__(self, valor_minimo: float = 100.00, taxa: float = 8.00):
        self.valor_minimo = valor_minimo
        self.taxa = taxa

    def calcular(self, subtotal: float) -> float:
        return 0.0 if subtotal >= self.valor_minimo else self.taxa

    def descricao(self) -> str:
        return f"Entrega grátis a partir de R$ {self.valor_minimo:.2f}"


class EntregaFactory(ABC):
    """Factory Method: subclasses definem qual estratégia de entrega será criada."""

    @abstractmethod
    def criar_frete(self) -> FreteStrategy:
        pass


class RetiradaFactory(EntregaFactory):
    def criar_frete(self) -> FreteStrategy:
        return FreteRetirada()


class FreteFixoFactory(EntregaFactory):
    def criar_frete(self) -> FreteStrategy:
        return FreteFixo()


class FretePromocionalFactory(EntregaFactory):
    def criar_frete(self) -> FreteStrategy:
        return FretePorValor()


@dataclass
class Carrinho:
    produtos: List[Produto] = field(default_factory=list)

    def adicionar(self, produto: Produto) -> None:
        if produto.quantidade <= 0:
            raise ValueError("A quantidade deve ser maior que zero.")
        if produto.preco < 0:
            raise ValueError("O preço não pode ser negativo.")
        self.produtos.append(produto)

    def subtotal(self) -> float:
        return sum(produto.subtotal() for produto in self.produtos)

    def aplicar_cupom(self, codigo: str) -> float:
        """Retorna o desconto. Neste exemplo, MERCADO10 concede 10%."""
        if codigo.strip().upper() == "MERCADO10":
            return self.subtotal() * 0.10
        return 0.0

    def finalizar(self, factory: EntregaFactory, cupom: str = "") -> dict:
        subtotal = self.subtotal()
        desconto = self.aplicar_cupom(cupom) if cupom else 0.0
        base_frete = max(subtotal - desconto, 0.0)
        frete_strategy = factory.criar_frete()
        frete = frete_strategy.calcular(base_frete)
        total = base_frete + frete
        return {
            "itens": self.produtos,
            "subtotal": subtotal,
            "desconto": desconto,
            "frete_descricao": frete_strategy.descricao(),
            "frete": frete,
            "total": total,
        }


def mostrar_resumo(resumo: dict) -> None:
    print("\n--- RESUMO DA COMPRA ---")
    for item in resumo["itens"]:
        print(f"{item.nome} x{item.quantidade}: R$ {item.subtotal():.2f}")
    print(f"Subtotal: R$ {resumo['subtotal']:.2f}")
    print(f"Desconto: R$ {resumo['desconto']:.2f}")
    print(f"{resumo['frete_descricao']}: R$ {resumo['frete']:.2f}")
    print(f"TOTAL: R$ {resumo['total']:.2f}")


def executar_exemplo() -> None:
    carrinho = Carrinho()
    carrinho.adicionar(Produto("Tomate", 6.50, 2))
    carrinho.adicionar(Produto("Banana", 5.00, 3))
    carrinho.adicionar(Produto("Alho", 4.00, 1))

    print("Sistema de Carrinho - Mercadinho")
    print("1 - Retirada no mercadinho")
    print("2 - Entrega com frete fixo")
    print("3 - Entrega promocional (grátis a partir de R$ 100)")
    escolha = input("Escolha a modalidade (1/2/3): ").strip()

    factories = {
        "1": RetiradaFactory(),
        "2": FreteFixoFactory(),
        "3": FretePromocionalFactory(),
    }
    factory = factories.get(escolha)
    if factory is None:
        print("Opção inválida. Será usada a retirada no mercadinho.")
        factory = RetiradaFactory()

    cupom = input("Cupom (ou Enter para não usar): ").strip()
    resumo = carrinho.finalizar(factory, cupom)
    mostrar_resumo(resumo)


if __name__ == "__main__":
    executar_exemplo()

import unittest
from main import (
    Carrinho, Produto, RetiradaFactory, FreteFixoFactory,
    FretePromocionalFactory
)


class TestCarrinho(unittest.TestCase):
    def setUp(self):
        self.carrinho = Carrinho()
        self.carrinho.adicionar(Produto("Maçã", 10.0, 2))

    def test_subtotal(self):
        self.assertEqual(self.carrinho.subtotal(), 20.0)

    def test_cupom_desconto(self):
        resumo = self.carrinho.finalizar(RetiradaFactory(), "MERCADO10")
        self.assertAlmostEqual(resumo["desconto"], 2.0)
        self.assertAlmostEqual(resumo["total"], 18.0)

    def test_retirada_sem_frete(self):
        resumo = self.carrinho.finalizar(RetiradaFactory())
        self.assertEqual(resumo["frete"], 0.0)

    def test_frete_fixo(self):
        resumo = self.carrinho.finalizar(FreteFixoFactory())
        self.assertEqual(resumo["frete"], 8.0)

    def test_frete_promocional_abaixo_do_minimo(self):
        resumo = self.carrinho.finalizar(FretePromocionalFactory())
        self.assertEqual(resumo["frete"], 8.0)


if __name__ == "__main__":
    unittest.main()

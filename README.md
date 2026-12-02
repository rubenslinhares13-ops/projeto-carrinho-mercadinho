# Sistema de Carrinho de Compras para Mercadinho

Projeto acadêmico de prova de conceito em Python.

## Requisitos
- Python 3.10 ou superior.
- Não utiliza bibliotecas externas.

## Como executar
Abra o terminal na pasta do projeto e execute:

```bash
python main.py
```

O programa apresenta as opções de retirada, frete fixo e frete promocional.
O cupom `MERCADO10` concede 10% de desconto sobre o subtotal.

## Padrões demonstrados
- **Factory Method (criacional):** as fábricas concretas criam a estratégia de frete adequada.
- **Strategy (comportamental):** cada modalidade de frete possui uma implementação própria de cálculo.

## Escopo
A prova de conceito utiliza produtos previamente cadastrados no código e não possui banco de dados,
interface gráfica, autenticação ou integração com pagamento. Esses itens não fazem parte do escopo
reduzido definido para o trabalho.

## Repositório
Após publicar esta pasta no GitHub, inserir o endereço real do repositório na documentação PDF.

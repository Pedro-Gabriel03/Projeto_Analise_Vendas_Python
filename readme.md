# Análise de Vendas com SQL e Python

## Sobre o projeto

Este projeto tem como objetivo desenvolver uma análise de vendas utilizando SQL e Python, simulando um cenário de análise de dados de uma empresa.

A aplicação utiliza um banco de dados relacional para armazenar informações sobre clientes, produtos, pedidos e itens vendidos. Os dados são disponibilizados em arquivos CSV, importados para o banco de dados e utilizados em consultas SQL para obter informações relevantes sobre as vendas.

O projeto foi desenvolvido com foco no aprendizado de análise de dados, manipulação de bancos de dados e integração entre Python e SQL.

## Objetivos

- Praticar a criação e organização de tabelas relacionais.
- Trabalhar com relacionamentos e chaves estrangeiras.
- Importar dados de arquivos CSV para um banco de dados.
- Utilizar SQL para consultar e analisar informações.
- Manipular dados com Python e Pandas.
- Desenvolver consultas para identificar informações relevantes sobre vendas.

## Tecnologias utilizadas

- **Python** — linguagem utilizada para processamento e automação.
- **SQL** — criação de tabelas e consultas ao banco de dados.
- **SQLite** — banco de dados relacional.
- **Pandas** — leitura e manipulação dos dados.

## Estrutura do projeto

```text
base_projeto_sql_python/
│
├── dados/
│   ├── clientes.csv
│   ├── produtos.csv
│   ├── pedidos.csv
│   └── itens_pedido.csv
│
├── sql/
│   └── criar_tabelas.sql
│
├── config.py
├── importar_dados.py
├── main.py
├── .gitignore
└── README.md
```

## Banco de dados

O banco de dados possui quatro tabelas principais:

| Tabela | Descrição |
|---|---|
| `clientes` | Informações dos clientes |
| `produtos` | Cadastro de produtos, preços e custos |
| `pedidos` | Informações dos pedidos realizados |
| `itens_pedido` | Produtos e quantidades de cada pedido |

As tabelas estão relacionadas por meio de chaves primárias e estrangeiras, garantindo a integridade dos dados.

## Funcionamento

O fluxo do projeto é dividido em etapas:

1. Os dados são disponibilizados em arquivos CSV.
2. O Python realiza a leitura dos arquivos utilizando Pandas.
3. As tabelas são criadas no banco de dados SQLite.
4. Os dados são importados para suas respectivas tabelas.
5. Consultas SQL relacionam clientes, pedidos e produtos.
6. Os resultados das consultas são utilizados para analisar as informações de vendas.

## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/Pedro-Gabriel03/Projeto_Analise_Vendas_Python.git
```

### 2. Acessar a pasta

```bash
cd base_projeto_sql_python
```

### 3. Criar um ambiente virtual

```bash
python -m venv .venv
```

Ativar o ambiente virtual no Windows:

```bash
.venv\Scripts\activate
```

### 4. Instalar as dependências

```bash
pip install pandas
```

### 5. Importar os dados

```bash
python importar_dados.py
```

Esse script cria as tabelas e importa os dados dos arquivos CSV para o banco de dados.

## Aprendizados

Durante o desenvolvimento deste projeto, são praticados conceitos como:

- Modelagem de banco de dados relacional.
- Criação de tabelas e relacionamentos SQL.
- Importação de dados CSV.
- Consultas com `JOIN`, `GROUP BY` e funções de agregação.
- Manipulação de dados com Pandas.
- Integração entre Python e SQLite.
- Análise de dados utilizando consultas SQL.


## Melhorias Futuras

O projeto está em desenvolvimento e possui oportunidades de expansão para aprimorar a análise dos dados e a apresentação dos resultados.

- Relatórios e visualização de dados
- Desenvolver uma planilha Excel para apresentar os resultados das consultas SQL.
- Criar gráficos para facilitar a visualização e interpretação dos dados.
- Elaborar um dashboard com indicadores de desempenho das vendas.
- Apresentar a evolução do faturamento ao longo dos meses.
- Analisar os produtos mais vendidos e com maior faturamento.
- Comparar o faturamento e o lucro estimado por produto.
- Identificar os clientes com maior volume de compras.

## Autor

Desenvolvido por **Pedro Dezani**.

Projeto desenvolvido para fins de aprendizado e construção de portfólio na área de programação, SQL e análise de dados.


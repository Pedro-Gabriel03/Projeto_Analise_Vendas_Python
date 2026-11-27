
import pandas as pd
from pathlib import Path
from config import get_connection

BASE_DIR = Path(__file__).resolve().parent

PASTA_DADOS = BASE_DIR / "dados"
ARQUIVO_SQL = BASE_DIR / "sql" / "criar_tabelas.sql"


def executar_sql(conexao):

    with open(ARQUIVO_SQL, "r", encoding="utf-8") as arquivo:
        script = arquivo.read()

    conexao.executescript(script)


def importar_csv(conexao, nome_arquivo, nome_tabela):
    caminho_csv = PASTA_DADOS / nome_arquivo

    dados = pd.read_csv(caminho_csv)

    dados.to_sql(
        nome_tabela,
        conexao,
        if_exists="append",
        index=False
    )

    print(f"Dados de {nome_tabela} importados com sucesso!")


def main():
    conexao = get_connection()

    try:
        executar_sql(conexao)

        importar_csv(conexao, "clientes.csv", "clientes")
        importar_csv(conexao, "produtos.csv", "produtos")
        importar_csv(conexao, "pedidos.csv", "pedidos")
        importar_csv(conexao, "itens_pedido.csv", "itens_pedido")

        conexao.commit()

        print("\nImportação concluída!")

    except Exception as erro:
        conexao.rollback()
        print(f"Erro durante a importação: {erro}")

    finally:
        conexao.close()


if __name__ == "__main__":
    main()

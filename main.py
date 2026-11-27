import pandas as pd
from pathlib import Path

from config import get_connection

BASE_DIR = Path(__file__).resolve().parent

ARQUIVO_SQL = BASE_DIR / "sql" / "consulta.sql"
ARQUIVO_EXCEL = BASE_DIR / "relatorios" / "relatorio_vendas.xlsx"


def main():
    conexao = get_connection()

    try:
        with open(ARQUIVO_SQL, "r", encoding="utf-8") as arquivo:
            consulta = arquivo.read()

        dados = pd.read_sql_query(consulta, conexao)
        print(dados)

        dados.to_excel(
            ARQUIVO_EXCEL,
            index=False
        )

        print("Relatório gerado com sucesso!")

    finally:
        conexao.close()

if __name__ == "__main__":
    main()

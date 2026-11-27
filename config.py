import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CAMINHO_BANCO = BASE_DIR / "banco.db"

def get_connection():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    return conexao
import sqlite3
from pathlib import Path
from dao_sql.database import Database

class DAO:
    conn = None
    nome_bd = Path(__file__).resolve().parent.parent / "agenda.db"

    @classmethod
    def abrir(cls):
        cls.conn = sqlite3.connect(cls.nome_bd)
        cls.conn.execute("PRAGMA foreign_keys = ON")
        Database.garantir_colunas_foto(cls.conn)

    @classmethod
    def fechar(cls):
        cls.conn.close()

    @classmethod
    def execute(cls, sql, params = None):

        cursor = cls.conn.cursor()
        cursor.execute(sql, params or [])
        cls.conn.commit()
        return cursor
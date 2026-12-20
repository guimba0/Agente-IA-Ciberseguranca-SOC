"""Demonstração local de login SQLite e SQL injection intencional.

A função verificar_login() é vulnerável de propósito. Não use em produção.
"""

import getpass
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("usuarios.db")


def criar_tabela(conexao):
    """Cria a tabela e uma conta de demonstração local."""
    conexao.execute(
        """
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT NOT NULL UNIQUE,
            senha TEXT NOT NULL
        )
        """
    )
    conexao.execute(
        "INSERT OR IGNORE INTO usuarios (usuario, senha) VALUES (?, ?)",
        ("aluno", "dio123"),
    )
    conexao.commit()


def verificar_login(conexao, usuario, senha):
    """Versão vulnerável: concatena entradas diretamente no SQL."""
    consulta = (
        "SELECT 1 FROM usuarios "
        f"WHERE usuario = '{usuario}' AND senha = '{senha}'"
    )
    return conexao.execute(consulta).fetchone() is not None


def verificar_login_seguro(conexao, usuario, senha):
    """Versão corrigida: envia os valores como parâmetros separados."""
    consulta = "SELECT 1 FROM usuarios WHERE usuario = ? AND senha = ?"
    parametros = (usuario, senha)
    return conexao.execute(consulta, parametros).fetchone() is not None


def main():
    print("Demonstração local de SQL injection — não use em produção.")
    print("Conta de teste: aluno / dio123")

    try:
        with sqlite3.connect(DB_PATH) as conexao:
            criar_tabela(conexao)
            usuario = input("Usuário: ")
            senha = getpass.getpass("Senha: ")

            # A versão vulnerável fica ativa para fins de demonstração.
            if verificar_login(conexao, usuario, senha):
                print("Login aceito.")
            else:
                print("Usuário ou senha inválidos.")
    except sqlite3.Error as erro:
        print(f"Erro no SQLite: {erro}")


if __name__ == "__main__":
    main()


# COMO CORRIGIR A SQL INJECTION:
# 1. Nunca monte consultas juntando strings com dados recebidos do usuário.
# 2. Em main(), troque verificar_login(...) por verificar_login_seguro(...).
# 3. A versão segura usa placeholders (?) e passa usuário/senha separadamente;
#    assim, o SQLite trata esses valores como dados, não como comandos SQL.
# 4. Esta correção trata SQL injection, mas não protege senhas armazenadas em texto
#    puro. Em um sistema real, armazene hashes com Argon2id ou bcrypt e evite
#    credenciais de demonstração fixas.

"""Login de laboratorio. NAo use em producao: este arquivo e propositalmente inseguro."""
import sqlite3
from sqlite3 import Error


def criar_banco():
    banco = sqlite3.connect(":memory:")
    banco.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
    banco.execute("INSERT INTO usuarios VALUES ('ana', 'senha-de-laboratorio')")
    return banco


def login(banco, usuario, senha):
    # Correção: Usar parâmetros de query (parameterized queries)
    consulta = "SELECT usuario FROM usuarios WHERE usuario = ? AND senha = ?"
    linha = banco.execute(consulta, (usuario, senha))
    return linha[0] if linha else None


if __name__ == "__main__":
    banco = criar_banco()
    usuario = input("Usuario: ")
    senha = input("Senha: ")
    print("Bem-vindo," if login(banco, usuario, senha) else "Acesso negado.", login(banco, usuario, senha) or "")

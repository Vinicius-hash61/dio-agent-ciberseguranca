"""Login de laboratorio. NAO use em producao: este arquivo e propositalmente inseguro."""
import sqlite3


def criar_banco():
    banco = sqlite3.connect(":memory:")
    banco.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
    banco.execute("INSERT INTO usuarios VALUES ('ana', 'senha-de-laboratorio')")
    return banco


def login(banco, usuario, senha):
    consulta = f"SELECT usuario FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
    linha = banco.execute(consulta).fetchone()
    return linha[0] if linha else None


if __name__ == "__main__":
    banco = criar_banco()
    usuario = input("Usuario: ")
    senha = input("Senha: ")
    print("Bem-vindo," if login(banco, usuario, senha) else "Acesso negado.", login(banco, usuario, senha) or "")

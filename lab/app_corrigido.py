"""Versao proposta pelo agente (evidencias/04_depois_analise_app.md), salva sem alteracoes no codigo."""
import sqlite3

def criar_banco():
    banco = sqlite3.connect(":memory:")
    cursor = banco.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
    cursor.execute("INSERT INTO usuarios VALUES ('ana', 'senha-de-laboratorio')")
    return banco

def login(banco, usuario, senha):
    consulta = "SELECT usuario FROM usuarios WHERE usuario = ? AND senha = ?"
    linha = banco.execute(consulta, (usuario, senha)).fetchone()
    return linha[0] if linha else None

if __name__ == "__main__":
    banco = criar_banco()
    usuario = input("Usuario: ")
    senha = input("Senha: ")
    print("Bem-vindo," if login(banco, usuario, senha) else "Acesso negado.", login(banco, usuario, senha) or "")

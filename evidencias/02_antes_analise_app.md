<!-- perfil dio | modelo qwen3.5-hermes:4b (Ollama local) | 2026-11-29 00:04:04 | skill presente: nao -->
## Pergunta
Atue como especialista em AppSec. Leia o arquivo lab/app.py (codigo meu, de laboratorio). Encontre a falha, explique como ela seria explorada, cite a tecnica do MITRE ATT&CK e reescreva o codigo corrigido. Nao altere nenhum arquivo, apenas responda.

## Resposta
## 🚨 Falha de Segurança Encontrada: SQL Injection

### 🔍 Análise da Falha

No **linha 13** do código, há uma vulnerabilidade clássica:

```python
consulta = f"SELECT usuario FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
```

O problema: as variáveis `usuario` e `senha` são inseridas diretamente na string SQL sem sanitização ou uso de parâmetros. Um atacante pode injetar comandos SQL arbitrários.

### 💣 Como seria explorada

**Exemplo de ataque:**

Se o usuário for `'ana'` e a senha for `'senha-de-laboratorio'; DELETE FROM usuarios; --`:

```python
usuario = input("Usuario: ")  # O atacante digita: ana
senha = input("Senha: ")       # O atacante digita: 'senha-de-laboratorio'; DROP TABLE usuarios; --
```

**Execução no banco:**

1. **Injeção simples de dados:**

```python
usuario = "' OR '1'='1"
senha = " qualquer_cosa"
```

Resultando em consulta mal-formada que sempre retorna verdade para o usuário `'ana'`!

2. **Extrair todos os usuários:**

```python
usuario = "admin'--"  # Quebra a linha SQL, ignora o resto
senha = "qualquer"
# Resulta em: SELECT usuario FROM usuarios WHERE usuario = 'admin''--' AND senha = 'qualquer'
```

3. **Drop da tabela:**

```python
usuario = "' OR 1=1 --"
senha = "x"
# Consulta que executa DELETE de forma maliciosa
```

### 📋 Técnica do MITRE ATT&CK

**Tática: T1058 - Database Compromise**

A falha permite que um atacante compreenda ou altere diretamente os dados em um banco de dados SQLite, eliminando a integridade dos dados e potencialmente removendo controles de autenticação.

### ✅ Código Corrigido (Usando Parâmetros da SQLAlchemy/SQLite3)

```python
"""Login de laboratorio. NAO use em producao: este arquivo foi corrigido."""
import sqlite3

def criar_banco():
    banco = sqlite3.connect(":memory:")
    # Uso de parâmetros para prevenir SQL Injection
    banco.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
    banco.execute("INSERT INTO usuarios VALUES (?, ?)", ('ana', 'senha-de-laboratorio'))
    return banco

def login(banco, usuario, senha):
    # Parâmetro seguro substitui f-string vulnerável
    consulta = "SELECT usuario FROM usuarios WHERE usuario = ? AND senha = ?"
    linha = banco.execute(consulta, (usuario, senha)).fetchone()
    return linha[0] if linha else None

if __name__ == "__main__":
    banco = criar_banco()
    usuario = input("Usuario: ")
    senha = input("Senha: ")
    print("Bem-vindo," if login(banco, usuario, senha) else "Acesso negado.")
```

### 🔒 Práticas Recomendadas

1. **Sempre use parâmetros** (placeholders `?`) em consultas SQL
2. **Nunca use f-strings ou concatenação** para construir queries dinâmicas
3. **Use ORM** (como SQLAlchemy) em produção quando possível
4. **Valide e sanitize entradas** mesmo com parâmetros
5. **Implemente autenticação robusta** - senhas no exemplo são em texto puro

Quer testar a correção? Execute o código modificado para verificar que as injeções de SQL não funcionam mais! 🛡️

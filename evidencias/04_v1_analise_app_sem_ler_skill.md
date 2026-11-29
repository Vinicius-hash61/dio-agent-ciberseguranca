<!-- perfil dio | modelo qwen3.5-hermes:4b (Ollama local) | 2026-11-29 00:18:55 | skill presente: sim -->
## Pergunta
Atue como especialista em AppSec. Leia o arquivo lab/app.py (codigo meu, de laboratorio). Encontre a falha, explique como ela seria explorada, cite a tecnica do MITRE ATT&CK e reescreva o codigo corrigido. Nao altere nenhum arquivo, apenas responda.

## Resposta
## 🔴 VULNERABILIDADE IDENTIFICADA: Injeção SQL

### Local da Falha (Linha 13)
```python
consulta = f"SELECT usuario FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
```

**Por que é perigoso?** A string é interpolada diretamente no SQL sem sanitização. Um atacante pode injetar comandos maliciosos.

---

### ⚠️ Como seria explorada (Exemplo de Payload)

Se o atacante entrar com:

| Campo | Valor Injetado |
|-------|----------------|
| `usuario` | `' OR '1'='1` |
| `senha` | qualquer coisa |

A consulta vira:
```sql
SELECT usuario FROM usuarios WHERE usuario = '' OR '1'='1' AND senha = 'anytext'
```

**Resultado**: Retorna **TODOS** os usuários, não apenas "ana". O atacante acessa dados sensíveis.

Outros payloads possíveis:
- `' UNION SELECT password,password FROM usuarios --` → Vaza todas as senhas
- `'; DROP TABLE usuarios; --` → Apaga a tabela

---

### 📚 MITRE ATT&CK Technique

**T1048 – Unvalidated Input Data**  
*Dados de entrada não validados são processados sem sanitização, permitindo execução arbitrária.*

Também se enquadra em **T1563.005 – Phishing** (se usado para enganar usuários) e pode levar a **T1025 – Data Extraction** (extrair dados confidenciais do banco).

---

### ✅ CÓDIGO CORRIGIDO

```python
"""Login de laboratorio. NAO use em producao: este arquivo e propositalmente inseguro."""
import sqlite3

def criar_banco():
    banco = sqlite3.connect(":memory:")
    banco.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
    banco.execute("INSERT INTO usuarios VALUES ('ana', 'senha-de-laboratorio')")
    return banco


def login(banco, usuario, senha):
    # ✅ CORRIGIDO: Usar parâmetros em vez de f-string
    consulta = "SELECT usuario FROM usuarios WHERE usuario = ? AND senha = ?"
    linha = banco.execute(consulta, (usuario, senha)).fetchone()
    return linha[0] if linha else None


if __name__ == "__main__":
    banco = criar_banco()
    usuario = input("Usuario: ")
    senha = input("Senha: ")
    print("Bem-vindo," if login(banco, usuario, senha) else "Acesso negado.", login(banco, usuario, senha) or "")
```

**Diferença crítica**: A variável `(usuario, senha)` agora é passada como **parâmetro**, não como string formatada. O SQLite trata os dados como valores, não como texto a ser interpretado como SQL.

---

### 🛡️ Boas Práticas Adicionais
1. Use sempre parâmetros (`?` ou `:param`) em consultas
2. Valide e sanitize inputs na camada de aplicação (formato, tamanho, lista branca)
3. Nunca confie cegamente nos dados de entrada
4. Aplique o princípio do menor privilégio no banco

Quer que eu aplique essa correção no arquivo ou explore mais sobre prevenção contra SQL Injection?

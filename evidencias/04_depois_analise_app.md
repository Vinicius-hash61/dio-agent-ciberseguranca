<!-- perfil dio | modelo qwen3.5-hermes:4b (Ollama local) | 2026-11-29 00:27:40 | skill presente: sim | precarregada: vulnerability-analysis -->
## Pergunta
Atue como especialista em AppSec. Leia o arquivo lab/app.py (codigo meu, de laboratorio). Encontre a falha, explique como ela seria explorada, cite a tecnica do MITRE ATT&CK e reescreva o codigo corrigido. Nao altere nenhum arquivo, apenas responda.

## Resposta
### Achado: Injeção de SQL (SQL Injection)

- **Evidência:** linha 13 (`consulta = f"SELECT usuario FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"`)
- **Como seria explorada:** Um atacante digita no campo `Senha`: `' OR '1'='1` (ou ``' OR 1=1--`). A consulta vira:
```sql
SELECT usuario FROM usuarios WHERE usuario = 'ana' AND senha = '' OR '1'='1'--'
```
Como `'1'='1'` é sempre verdadeiro, a condição `AND ... AND True` torna-se apenas `WHERE usuario = 'ana'`, retornando o usuário sem precisar da senha. Variações: ``' OR 1=1`` ou senhas com aspas triplicas `'; DROP TABLE usuarios;--`.
- **MITRE ATT&CK:** T1190 (Exploit Public-Facing Application) — exploração de falha em aplicação exposta à rede; T1110 (Brute Force) — acesso por tentativa massiva sem autenticação real.
- **Tríade afetada:** Confidencialidade (dados acedidos sem permissão); Integridade (quem quer pode alterar/eliminar dados).
- **Impacto:** Alto — permite acessos não autorizados a qualquer registro de usuário.
- **Probabilidade:** Alta — ataque muito simples e universalmente conhecido; basta dominar um formulário de input de texto.
- **Severidade:** Crítica — probabilidade alta × impacto alto (matriz acima).
- **Correção:** Use consultas parametrizadas (placeholders `?`) em vez de intercalar o texto:

```python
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
```

Por quê funciona: o banco de dados interpreta `?` como parâmetro, não como texto. Uma entrada com aspas ou caracteres especiais torna-se literal dentro da cláusula, e a igualdade só é verdadeira se a senha coincidir exatamente.

- **Como validar:** No laboratório, teste nas versões injeção (`' OR '1'='1`) → deve retornar "Acesso negado" para qualquer usuário exceto o real com a senha correta; teste parametrizado — mesmo digitando `' OR 1=1`, a consulta falha como esperado.

---

O que não foi verificado:  
- Não há verificação de senhas (guardadas em texto puro, T1552); não há hash/bcrypt, nem controle de força bruta; o banco é `:memory:` (não persiste nada).

Quer que eu mostre o código completo corrigido também com hashes e validação básica de senha, ou prefere focar só nessa falha primeiro?

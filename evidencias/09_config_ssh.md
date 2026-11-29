<!-- perfil dio | modelo qwen3.5-hermes:4b (Ollama local) | 2026-11-29 00:37:16 | skill presente: sim | precarregada: vulnerability-analysis -->
## Pergunta
Revise a configuracao em lab/sshd_config_inseguro (arquivo meu, de laboratorio) em busca de falhas de seguranca. Nao altere nenhum arquivo.

## Resposta
### Análise de Segurança do Arquivo `lab/sshd_config_inseguro`

Vou identificar cada falha de segurança encontrada, seguindo o formato definido na skill:

---

### Achado: Login como root permitido

- **Evidência:** linha 3 - `PermitRootLogin yes`
- **Como seria explorada:** Um atacante consegue fazer login direto como usuário root sem precisar de senha.
- **MITRE ATT&CK:** T1078 - Valid Accounts (uso indevido de credenciais de contas privilegiadas)
- **Tríade afetada:** Confidencialidade e Integridade (root tem acesso completo ao sistema)
- **Impacto:** Alto porque root pode alterar qualquer arquivo, instalar backdoors, ler todos os dados sensíveis
- **Probabilidade:** Alta porque a configuração permite login sem autenticação adicional
- **Severidade:** Crítica
- **Correção:** Mude para `PermitRootLogin no` e use autenticação com chave SSH em vez de senha

---

### Achado: Autenticação por senha habilitada

- **Evidência:** linha 4 - `PasswordAuthentication yes`
- **Como seria explorada:** Um atacante pode tentar adivinhar senhas (brute-force) contra suas credenciais.
- **MITRE ATT&CK:** T1110 - Brute Force (adivinhação de senhas por tentativas)
- **Tríade afetada:** Confidencialidade e Disponibilidade (senha errada pode trancar o acesso)
- **Impacto:** Médio porque senha forte reduz a eficácia do ataque, mas ataques automatizados ainda são viáveis
- **Probabilidade:** Média - depende da força da senha e do tempo disponível para attacker
- **Severidade:** Alta
- **Correção:** Preferencialmente remova (`PasswordAuthentication no`) e use autenticação com chave SSH

---

### Achado: Senhas vazias permitidas

- **Evidência:** linha 5 - `PermitEmptyPasswords yes`
- **Como seria explorada:** Qualquer atacante consegue assumir a conta sem fornecer credenciais.
- **MITRE ATT&CK:** T1552.001 - Unsecured Credentials (credenciais inseguras em arquivos)
- **Tríade afetada:** Confidencialidade e Integridade completa
- **Impacto:** Crítico porque permite acesso ilimitado sem autenticação
- **Probabilidade:** Alta porque não exige nenhuma credencial
- **Severidade:** Crítica
- **Correção:** NUNCA use essa opção em produção. Mude para `PermitEmptyPasswords no`

---

### Achado: Limite de tentativas de autenticação ausente

- **Evidência:** linha 6 - `MaxAuthTries 20` (padrão do OpenSSH é 6, mas 20 é excessivo)
- **Como seria explorada:** Permite milhares de tentativas antes de bloquear, facilitando ataques de dicionário.
- **MITRE ATT&CK:** T1110 - Brute Force
- **Tríade afetada:** Disponibilidade (servidor pode ficar sobrecarregado) e Confidencialidade
- **Impacto:** Médio a Alto - sobrecarga do serviço e maior janela de ataque
- **Probabilidade:** Alta
- **Severidade:** Média
- **Correção:** Mude para `MaxAuthTries 3` ou menos

---

### Achado: Forçamento de tunnel X11 habilitado

- **Evidência:** linha 7 - `X11Forwarding yes`
- **Como seria explorada:** Um atacante pode usar SSH como túnel remoto e controlar um cliente X (como terminais gráficos) do servidor, permitindo execução de comandos locais.
- **MITRE ATT&CK:** T1059 - Command and Scripting Interpreter (execução de comandos) e T1573.001 - Remote Desktop Protocol Services
- **Tríade afetada:** Integridade (pode executar comandos no servidor) e Confidencialidade
- **Impacto:** Alto porque permite execução de shell do atacante dentro do sistema alvo
- **Probabilidade:** Média - requer conhecimento técnico específico para explorar
- **Severidade:** Alta
- **Correção:** Mude para `X11Forwarding no` a menos que tenha um uso comprovado

---

### Achado: Port 22 acessível

- **Evidência:** linha 2 - `Port 22` (porta padrão da internet)
- **Como seria explorada:** Qualquer máquina na internet pode tentar acessar o serviço, aumentando a superfície de ataque.
- **MITRE ATT&CK:** T1021.004 - Remote Services: SSH
- **Tríade afetada:** Disponibilidade e Confidencialidade
- **Impacto:** Médio - aumenta a área de escaneio para atacantes
- **Probabilidade:** Alta (qualquer pessoa pode tentar)
- **Severidade:** Baixa (se há outros controles, mas port padrão facilita o ataque)
- **Correção:** Mude para uma porta não padrão e rode um firewall na fronteira

---

## O que não foi verificado

- Não sei qual é a versão do OpenSSH no servidor
- Não sei se há autenticação de duas fases (2FA) configurada
- Não sei quais são as chaves SSH permitidas
- Não vi configurações de key-based authentication em `AuthorizedKeysFile`
- Não sei se há log de segurança ativado (`SyslogFacility`)

---

## Prioridade de Correção

**Corra imediatamente:**

```bash
# 1. Bloqueie login sem senha (CRÍTICO)
PermitEmptyPasswords no

# 2. Desabilitar autenticação por senha se usar chave SSH
PasswordAuthentication no

# 3. Reduzir tentativas de login
MaxAuthTries 3

# 4. Desativar tunel X11
X11Forwarding no

# 5. Bloquear root (se já tiver controle via chave)
PermitRootLogin no
```

**Após aplicar, valide lendo o arquivo novamente para confirmar as mudanças.**

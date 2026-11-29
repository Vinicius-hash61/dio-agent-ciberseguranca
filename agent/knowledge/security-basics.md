# Fundamentos de segurança

Base para a skill de análise de vulnerabilidade.

## Conceitos

- **Ativo:** o que tem valor e precisa de proteção (dados, serviço, conta, servidor).
- **Vulnerabilidade:** uma fraqueza que pode ser explorada. Ex.: consulta SQL montada com o texto digitado.
- **Ameaça:** quem ou o que pode explorar a fraqueza. Ex.: um atacante na internet, um erro humano, uma falha de disco.
- **Risco:** a chance de a ameaça explorar a vulnerabilidade, combinada com o estrago que isso causa.

## Tríade CID

- **Confidencialidade:** só vê a informação quem pode. Quebra quando há vazamento ou acesso indevido.
- **Integridade:** a informação não é alterada sem permissão. Quebra quando alguém muda ou apaga dados.
- **Disponibilidade:** o serviço funciona quando é preciso. Quebra quando ele cai ou o acesso é perdido.

## Como avaliar o risco

- **Impacto:** o que acontece se a falha for explorada.
- **Probabilidade:** quão fácil é explorar. Considere se está exposto à internet, se exige login e se exige conhecimento especial.
- **Severidade:** combine os dois pela matriz.

| Probabilidade \ Impacto | Baixo | Médio | Alto |
|---|---|---|---|
| **Alta** | Média | Alta | Crítica |
| **Média** | Baixa | Média | Alta |
| **Baixa** | Baixa | Baixa | Média |

## Técnicas do MITRE ATT&CK mais usadas aqui

Conferidas em https://attack.mitre.org em 29/11/2026. Fora desta tabela, confirme no site antes de citar.

| Código | Nome | Quando se aplica |
|---|---|---|
| T1190 | Exploit Public-Facing Application | Explorar falha ou má configuração em algo exposto à internet, como SQL Injection em uma aplicação |
| T1078 | Valid Accounts | Uso indevido de credenciais de contas que existem |
| T1110 | Brute Force | Adivinhar senhas por tentativas |
| T1133 | External Remote Services | Entrar ou permanecer por serviços remotos expostos, como VPN |
| T1552.001 | Unsecured Credentials: Credentials In Files | Senhas ou chaves guardadas em arquivos |
| T1021.004 | Remote Services: SSH | Mover-se entre máquinas por SSH com contas válidas |
| T1059 | Command and Scripting Interpreter | Executar comandos ou scripts no alvo |

## Boas práticas

- Nunca montar comando ou consulta juntando o texto que a pessoa digitou: use consultas parametrizadas.
- Guardar senhas com hash próprio para senhas (Argon2, scrypt ou bcrypt), nunca em texto puro.
- Não deixar segredos no código nem no repositório.
- Menor privilégio: cada conta e serviço só com o necessário.
- Expor o mínimo: fechar portas e serviços sem uso.
- Manter o sistema atualizado.
- Registrar eventos e acompanhar os registros.
- Ter backup e testar a restauração.
- Antes de mexer em firewall ou SSH, garantir outra forma de acesso.

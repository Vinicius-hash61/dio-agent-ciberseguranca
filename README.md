# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## 🛡️ Especialização: mentor de cibersegurança

Nesta versão, o DIO Agent analisa vulnerabilidades como um profissional de segurança: em um cenário sem detalhes, **pergunta o contexto antes de sugerir comandos**; em código ou configuração, mostra a evidência, avalia impacto, probabilidade e severidade e orienta a correção. Nenhum modelo foi treinado: tudo vem de arquivos.

**Por que essa especialização:** com o assunto segurança, o agente sem ajustes respondia com comandos soltos, sem perguntar nada, e citava técnicas erradas do MITRE ATT&CK.

### Arquivos criados ou alterados

| Arquivo | O que é |
|---|---|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Roteiro que o agente segue, com regras defensivas |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Explicação da skill para pessoas |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Conceitos, tríade CID, matriz de severidade, técnicas do MITRE ATT&CK e boas práticas |
| [`agent/persona.md`](agent/persona.md) | Novo trecho sobre o comportamento em segurança |
| [`AGENTS.md`](AGENTS.md) | Linha na tabela de skills, base de conhecimento e passo obrigatório de segurança |
| [`lab/`](lab/) | Código e configuração de laboratório, propositalmente inseguros, e o teste do login |
| [`evidencias/`](evidencias/) | Perguntas, respostas do agente, testes e verificação |

### Como rodar no Hermes

1. Instale o [Hermes](https://hermes-agent.nousresearch.com/docs) e escolha um modelo. Aqui foi usado um modelo local no [Ollama](https://ollama.com), sem custo de API:

```bash
ollama pull qwen3.5:4b
ollama create qwen3.5-hermes:4b -f evidencias/Modelfile   # o Hermes exige contexto de 64 mil
hermes profile create dio --no-skills
hermes -p dio config set model.provider custom
hermes -p dio config set model.base_url http://127.0.0.1:11434/v1
hermes -p dio config set model.default qwen3.5-hermes:4b
hermes -p dio config set model.context_length 65536
```

2. No arquivo `config.yaml` do perfil `dio`, aponte o Hermes para as skills do projeto:

```yaml
skills:
  external_dirs:
    - /caminho/completo/para/dio-agent/skills
```

3. Em um terminal **aberto na pasta do projeto**, inicie com a skill carregada:

```bash
hermes -p dio -t file,skills -s vulnerability-analysis
```

Os testes registrados usaram o modo de pergunta única (`-z`), pelo script [`evidencias/rodar.sh`](evidencias/rodar.sh).

### Melhoria escolhida

Relatório sempre no mesmo formato, **testado com um segundo cenário** (configuração SSH insegura) e conferido por um script sem IA, o [`verificar_relatorio.py`](evidencias/verificar_relatorio.py), que checa campos, matriz de severidade e códigos do MITRE.

### Resultados

Cada linha é **uma única execução**, com um modelo local de 4 bilhões de parâmetros. São indícios, não uma medida de qualidade.

**Análise do `app.py`**

| Configuração | Abriu a skill? | MITRE ATT&CK | Código sugerido |
|---|---|---|---|
| [Sem a skill](evidencias/02_antes_analise_app.md) | não existia | T1058 com nome inventado | não testado |
| [Skill na tabela do `AGENTS.md`](evidencias/04_v1_analise_app_sem_ler_skill.md) | não | três códigos fora de contexto | não testado |
| [Instrução reforçada](evidencias/04_v2_instrucao_reforcada_sem_ler_skill.md) | não | T1190, com sub-técnica inventada | [quebrou o login: 0/5](evidencias/06_teste_codigo_sugerido_v2.txt) |
| [Skill carregada pelo Hermes](evidencias/04_depois_analise_app.md) | sim | T1190 (citou também T1110 e T1552) | [passou: 5/5](evidencias/07_teste_app_corrigido.txt) |

O [login vulnerável](evidencias/01_teste_app_vulneravel.txt) acerta 2 de 5 casos.

**Outros cenários, com a skill carregada**

- [Servidor exposto](evidencias/05_depois_servidor.md): fez uma pergunta de contexto, sem comandos. [Sem a skill](evidencias/03_antes_servidor.md), despejou uma lista de comandos, com `ufw enable` antes de liberar o SSH.
- [Nova varredura do código corrigido](evidencias/08_revarredura.md): confirmou a mitigação do SQL Injection, mas **não apontou a senha em texto puro** e não usou o formato da skill.
- [Configuração SSH](evidencias/09_config_ssh.md): encontrou as seis linhas e usou o formato, mas a [verificação](evidencias/10_verificacao.txt) mostra **severidade correta em 2 de 6**, nenhum campo "Como validar" e um código fora da tabela (T1573.001). Há também afirmações erradas no texto, como dizer que `PermitRootLogin yes` dispensa senha.

### O que aprendi

- Escrever a skill não garante que o agente a use: na análise de código, foi preciso carregá-la pelo harness.
- O formato fixo facilita conferir, e a conferência mostrou que o modelo erra a própria matriz.
- Toda correção sugerida precisa de teste.

### Limites

A skill não é um scanner. Use somente em sistemas seus ou com autorização e revise cada achado.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Análise de vulnerabilidade](skills/vulnerability-analysis/SKILL.md) | Analisa código, configuração ou servidor seu: pergunta o contexto, avalia o risco e orienta a correção | "Analise o lab/app.py como especialista em AppSec." |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre a DIO
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
├── lab/                     Exemplos inseguros de laboratório e testes
├── evidencias/              Perguntas, respostas e verificação
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀

# 🤖 Agentes B2B — Sistema Inteligente de Atendimento Corporativo

> Sistema multiagente baseado em **CrewAI** para triagem, diagnóstico técnico, avaliação de impacto e resposta automática a chamados corporativos B2B.

---

## 📋 Visão Geral

Este projeto simula o fluxo completo de atendimento de suporte corporativo da **TechFlow Solutions**, utilizando uma equipe de agentes de IA que trabalham de forma colaborativa e sequencial para:

1. **Triar** o chamado recebido
2. **Diagnosticar** tecnicamente o problema
3. **Avaliar** o impacto no negócio do cliente
4. **Redigir** uma resposta profissional para o cliente

O sistema consulta uma base de dados SQLite com cadastro de clientes e uma base de conhecimento corporativo (manual da empresa) para embasar as decisões dos agentes.

---

## 🏗️ Arquitetura

```
agentes-b2b/
├── main.py                        # Pipeline principal com os 4 agentes e tarefas
├── main_1.py / main_2.py ...      # Versões intermediárias de desenvolvimento
├── cria_db.py                     # Script para popular o banco de dados
├── clientes.db                    # Banco SQLite com 30 clientes cadastrados
├── resposta.md                    # Saída gerada: resposta ao cliente
├── knowledge/
│   └── conhecimento/
│       └── empresa.md             # Manual corporativo da TechFlow Solutions
├── pyproject.toml
├── requirements.txt
└── .env                           # Chave de API OpenAI
```

---

## 🧠 Agentes

| Agente | Papel | Responsabilidade |
|--------|-------|------------------|
| `analista` | Analista de Chamados Corporativos | Triagem: classifica o problema, prioridade e informações necessárias |
| `especialista_tecnico` | Especialista Técnico | Diagnóstico técnico com consulta ao cadastro do cliente |
| `analista_negocio` | Analista de Impacto no Negócio | Avalia risco financeiro, operacional e urgência |
| `gerente_atendimento` | Gerente de Atendimento | Redige resposta final profissional para o cliente |

---

## ⚙️ Fluxo de Tarefas (Sequential Process)

```
Chamado recebido
      │
      ▼
┌─────────────┐
│   Triagem   │  ← analista
└──────┬──────┘
       │
       ▼
┌─────────────────┐
│  Diagnóstico    │  ← especialista_tecnico + consultar_cliente (tool)
│   Técnico       │
└────────┬────────┘
         │
         ▼
┌──────────────────┐
│ Avaliação de     │  ← analista_negocio
│ Impacto          │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ Resposta ao      │  ← gerente_atendimento
│ Cliente          │  → salvo em resposta.md
└──────────────────┘
```

---

## 🛠️ Ferramentas (Tools)

### `consultar_cliente(nome: str)`
Consulta o banco de dados SQLite (`clientes_db.db`) pelo nome da empresa.

Retorna:
- **Nome** da empresa
- **Status** do contrato: `Ativo`, `Suspenso` ou `Inativo`
- **Plano**: `Basic`, `Professional` ou `Enterprise`
- **Cidade** e **Segmento**

> ⚠️ O agente técnico é instruído a verificar o status cadastral **antes** de diagnosticar falha técnica — um cliente suspenso pode estar bloqueado administrativamente.

---

## 📚 Base de Conhecimento

O diretório `knowledge/conhecimento/` contém o manual corporativo da **TechFlow Solutions** em formato Markdown, incluindo:

- Produtos: TechFlow Maintenance, Logistics e Service Desk
- Política de SLA por prioridade (Crítica: 4h / Alta: 8h / Média: 24h / Baixa: 72h)
- Regras de escalação de chamados
- Política de comunicação com clientes
- Indicadores estratégicos (disponibilidade 99,90%)
- Integrações: SAP, Oracle ERP, Microsoft Dynamics, Power BI

---

## 🚀 Como Executar

### 1. Pré-requisitos

- Python 3.12+
- Conta na [OpenAI](https://platform.openai.com) com acesso ao `gpt-4.1-mini`

### 2. Instalar dependências

```bash
# Com uv (recomendado)
uv sync

# Ou com pip
pip install -r requirements.txt
```

### 3. Configurar a chave de API

Crie um arquivo `.env` na raiz do projeto:

```env
OPENAI_API_KEY=sua-chave-aqui
```

### 4. Criar o banco de dados

Execute este script uma única vez para popular o banco com os 30 clientes:

```bash
python cria_db.py
```

### 5. Executar o pipeline

```bash
python main.py
```

A resposta final para o cliente será salva automaticamente em `resposta.md`.

---

## 💬 Exemplo de Chamado

```
"Parece que nosso sistema parou, todos aqui na Delta Mineração estão 
dizendo que a aplicação não funciona mais."
```

**O que acontece internamente:**
1. O analista classifica o chamado como **Crítico** (sistema indisponível)
2. O especialista técnico consulta o banco → descobre que **Delta Mineração** está com status **Suspenso**
3. O analista de negócio avalia que o impacto é alto, mas o bloqueio pode ser contratual
4. O gerente de atendimento redige uma resposta profissional reconhecendo o problema sem atribuir causa definitiva

---

## 🗄️ Banco de Dados de Clientes

O arquivo `clientes.db` contém 30 empresas de diferentes segmentos:

| Segmento | Exemplos |
|----------|----------|
| Indústria | Alfa Industrial, Chi Industrial, Nexus Industrial |
| Logística | Beta Logística, Rho Log, Titan Logística |
| Energia | Gamma Energia, Mu Energia, Prime Energia |
| Mineração | Delta Mineração |
| Tecnologia | Kappa Solutions, Pi Sistemas, Omega Tecnologia |
| Agronegócio | Eta Agronegócio |
| Farmacêutica | Upsilon Pharma |

**Status dos contratos:**
- **Ativo** — operando normalmente
- **Suspenso** — Delta Mineração, Nu Equipamentos, Phi Transportes
- **Inativo** — Theta Metalúrgica, Vertex Automação

---

## 📦 Dependências Principais

| Pacote | Versão | Função |
|--------|--------|--------|
| `crewai` | >= 1.15.2 | Framework multiagente |
| `python-dotenv` | >= 1.2.2 | Carregamento de variáveis de ambiente |

**Modelo LLM:** `openai/gpt-4.1-mini` (temperatura 0.2 para respostas mais determinísticas)

---

## 🔐 Variáveis de Ambiente

| Variável | Descrição |
|----------|-----------|
| `OPENAI_API_KEY` | Chave de acesso à API da OpenAI |

---

## 📄 Saída Gerada

Após a execução, o arquivo `resposta.md` conterá:

- **Mensagem ao cliente** — reconhecimento do problema, situação atual e próximos passos
- **Lista interna de ações** — guia para a equipe de suporte dar continuidade ao atendimento

---

## 🤝 Contribuindo

1. Crie uma branch: `git checkout -b feature/minha-feature`
2. Faça suas alterações seguindo as políticas de desenvolvimento da TechFlow
3. Abra um Pull Request com descrição clara das mudanças

---

*Desenvolvido como projeto de estudo de sistemas multiagente com CrewAI aplicados ao contexto B2B corporativo.*

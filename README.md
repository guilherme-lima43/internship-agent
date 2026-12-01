# 🤖 Internship Agent — Assistente de Carreira com IA

Agente conversacional em linha de comando (CLI) desenvolvido em Python que auxilia desenvolvedores na busca por oportunidades na área de tecnologia, integrando modelos de linguagem da **Azure OpenAI** com consulta em tempo real a agregadores de vagas.

---

## ✨ Funcionalidades

- **Busca Inteligente de Vagas:** Consulta oportunidades ativas nos últimos 7 dias em plataformas como LinkedIn, Indeed e Glassdoor filtradas por cargo e localização.
- **Memória de Sessão:** Mantém o contexto da conversa durante a execução para refinar buscas e tirar dúvidas sobre carreira.
- **Resiliência (Fallback Automático):** Caso a API externa falhe ou a chave não esteja configurada, o agente recorre automaticamente a uma base local (`mock_data/jobs.json`) para não interromper o fluxo do usuário.
- **Suporte Bilíngue:** Responde em Português (PT-BR) por padrão ou em Inglês, conforme a preferência do usuário.

---

## 🛠️ Tecnologias Utilizadas

- **Linguagem:** Python 3.10+
- **Orquestração de Agentes:** Microsoft Agent Framework (`agent-framework`)
- **LLM:** Azure OpenAI
- **Integração & Validação:** `requests`, `pydantic`, `python-dotenv`
- **API Externa:** Internships API (via RapidAPI)

---

## 📁 Estrutura do Projeto

```text
├── agent.py              # Configuração do cliente Azure OpenAI e definição do agente
├── main.py               # Loop principal da interface CLI e gerenciamento de sessão
├── requirements.txt      # Dependências do projeto
├── .env                  # Variáveis de ambiente (não versionado)
├── tools/
│   └── search_jobs.py    # Tool de busca de vagas na RapidAPI com fallback local
└── mock_data/
    └── jobs.json         # Dados simulados para contingência

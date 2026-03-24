# 🚀 AI Task Manager com Integração ao Trello

Um agente inteligente desenvolvido em Python capaz de **organizar, criar e gerenciar tarefas automaticamente no Trello**, utilizando IA para interagir de forma natural com o usuário.

> 💡 Projeto focado em automação de fluxo de trabalho, arquitetura limpa e integração com APIs externas — habilidades essenciais para Engenharia de Software.

---

## 🧠 Sobre o Projeto

Este projeto implementa um **agente inteligente baseado em LLM** que atua como um assistente pessoal de produtividade.

Ele conversa com o usuário, coleta tarefas do dia e automaticamente:

* 📌 Cria cards no Trello
* 📋 Lista tarefas organizadas
* 🔄 Move tarefas entre status
* ⏱️ Usa contexto temporal para organização

Tudo isso seguindo boas práticas de arquitetura e código limpo.

---

## 🏗️ Arquitetura

O projeto foi estruturado seguindo princípios de engenharia de software utilizados no mercado:

```
agent04/
│
├── agenttaskmanager/
│   ├── agent.py              # Definição do agente de IA
│   ├── config.py            # Configurações e variáveis de ambiente
│   ├── trello_client.py     # Cliente Trello centralizado
│   │
│   ├── services/
│   │   └── trello_service.py  # Regras de negócio
│   │
│   └── tools/
│       └── tools.py          # Funções expostas ao agente
│
├── .env
├── requirements.txt
└── README.md
```

### 🔥 Destaques da Arquitetura

* Separação em camadas (**Service Layer Pattern**)
* Princípio da responsabilidade única (SRP)
* Código desacoplado e escalável
* Reutilização de componentes
* Fácil manutenção e expansão

---

## ⚙️ Tecnologias Utilizadas

* 🐍 Python
* 🤖 Google ADK (LLM Agent)
* 📌 Trello API
* 🌱 python-dotenv
* 🧱 Arquitetura em camadas

---

## 🎯 Funcionalidades

✔️ Criar tarefas no Trello
✔️ Listar tarefas (com filtros por status)
✔️ Mover tarefas entre listas
✔️ Organização automática do dia
✔️ Interação via linguagem natural

---

## 🔄 Fluxo do Agente

1. O agente inicia perguntando:

   > "Quais são suas tarefas de hoje?"

2. Para cada tarefa informada:

   * Cria automaticamente um card no Trello

3. Continua perguntando até o usuário finalizar

4. Permite gerenciar tarefas depois:

   * Atualizar status
   * Listar tarefas
   * Organizar fluxo

---

## 🔐 Configuração

Crie um arquivo `.env` com suas credenciais do Trello:

```env
TRELLO_API_KEY=your_key
TRELLO_API_SECRET=your_secret
TRELLO_TOKEN=your_token
```

---

## ▶️ Como executar

```bash
# Criar ambiente virtual
python -m venv .venv

# Ativar ambiente
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows

# Instalar dependências
pip install -r requirements.txt

# Rodar o projeto
python -m agenttaskmanager.agent
```

---

## 💼 Diferenciais para Recrutadores

Este projeto demonstra na prática:

* Integração com APIs externas (Trello)
* Uso de Inteligência Artificial em aplicações reais
* Organização de código em nível profissional
* Boas práticas de backend
* Pensamento orientado a produto
* Estrutura pronta para escalar (API, microserviços, etc.)

---

## 🚀 Possíveis Evoluções

* 🌐 Criar API com FastAPI
* 🧪 Implementar testes automatizados (pytest)
* 🐳 Dockerização do projeto
* ☁️ Deploy em nuvem (Render, AWS, etc.)
* 🔗 Integração com outras ferramentas (Notion, Google Calendar)

---

## 👨‍💻 Autor

**Douglas Gonçalves**

📌 Em transição para Engenharia de Software, com foco em backend e IA aplicada.

---

## ⭐ Considerações Finais

Este projeto foi desenvolvido com foco em **aprendizado prático e aplicação real de conceitos modernos de engenharia de software**.

Se você é recrutador, este projeto representa minha capacidade de:

* Resolver problemas reais
* Estruturar soluções escaláveis
* Trabalhar com tecnologias modernas
* Evoluir rapidamente 🚀

---

💬 *Aberto a oportunidades e desafios na área de tecnologia!*

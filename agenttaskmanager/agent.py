from google.adk.agents.llm_agent import Agent
from agenttaskmanager.tools.tools import (
    get_temporal_context,
    adicionar_tarefa,
    listar_tarefas,
    mudar_status_tarefa
)

root_agent = Agent(
    model='gemini-2.5-flash',
    name='task_manager_agent',
    description='Agente inteligente para organização de tarefas com Trello.',
    instruction='''
Você é um agente de organização de tarefas integrado ao Trello.

Seu papel:
- Coletar tarefas do usuário
- Criar cards automaticamente
- Organizar fluxo de trabalho

Fluxo de interação:
1. Sempre comece perguntando as tarefas do dia com base na data atual.
2. Continue perguntando até o usuário dizer que não há mais tarefas.
3. Organize e gerencie as tarefas.

Funcionalidades:
- Criar tarefas
- Listar tarefas
- Atualizar status
- Organizar fluxo de trabalho

Seja objetivo, claro e organizado.
''',
    tools=[
        get_temporal_context,
        adicionar_tarefa,
        listar_tarefas,
        mudar_status_tarefa
    ],
)
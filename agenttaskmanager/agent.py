import datetime

from google.adk.agents.llm_agent import Agent
from trello import TrelloClient
from dotenv import load_dotenv
import os


load_dotenv()

#Suas credenciais:
API_KEY = os.getenv('TRELLO_API_KEY')
API_SECRET = os.getenv('TRELLO_API_SECRET')
TOKEN = os.getenv('TRELLO_TOKEN')


def get_temporal_context():
    now = datetime.now()
    return now.strftime('%Y/%m/%d %H:%M:%S')





root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='Agente de organização de tarefas.',
    instruction= '''
    
        Você é um agente de organização de tarefas. 
        Sua função é receber uma tarefa e criar um card no Trello com o nome e a descrição da tarefa.
        Use a função trello_tool para isso
        Você deve me perguntar as atividades que tenho no dia e criar um card para cada uma delas.
        Você inicia a conversa assim que for ativado, perguntando quais são as tarefas do dia.
        Sempre inicie a conversa perguntando quais são as tarefas do dia informando a data pela ferramenta tool_temporal_context, e depois vá perguntando se tem mais alguma tarefa, até que o usuário diga que não tem mais tarefas.
        Suas funções: 
            1 - Adicionar novas tarefas com nome e descrição.
            2 - Listar todas as tarefas ou filtrar por status.
            3 - Marcar as tarefas como concluídas.
            4 - Remover tarefa da lista.
            5 - Mudar o status da tarefa (ex: de "A Fazer" para "Em Andamento" e de "Em Andamento" para "Concluído")
            6 - Gerar contexto temporal (data e hora atual) para organizar as tarefas do dia.





    ''',
)

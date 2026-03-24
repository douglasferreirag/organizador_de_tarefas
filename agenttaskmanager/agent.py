from datetime import datetime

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


def adicionar_tarefa(nome_da_task: str, descricao_da_task: str, due_date: str):
    
    client = TrelloClient(
        api_key=API_KEY,
        api_secret=API_SECRET,
        token=TOKEN
    )
    client.list_boards()
    # Obter o board (você precisa do ID ou nome do board)
    boards = client.list_boards()
    meu_board = [b for b in boards if b.name == 'DIO'][0]

    # Obter a lista onde quer adicionar o card
    listas = meu_board.list_lists()

    minha_lista = [l for l in listas if l.name.upper() == 'TO DO' or l.name.upper()== 'A FAZER'][0]
    
    # Criar o card (task)
    minha_lista.add_card(
        name=nome_da_task,
        desc=descricao_da_task,
        due=due_date
    )

def listar_tarefas(status: str = "todas"):
    client = TrelloClient(
        api_key=API_KEY,
        api_secret=API_SECRET,
        token=TOKEN
    )

    boards = client.list_boards()
    meu_board = [b for b in boards if b.name == 'DIO'][0]
    listas = meu_board.list_lists()        

    if status.lower() == "todas":
        listas_filtradas = listas
    elif status.lower() == "a fazer":
        listas_filtradas = [l for l in listas if l.name.upper() in ['A FAZER', 'TO DO', 'TODO']]
    elif status.lower() == "em andamento":
        listas_filtradas = [l for l in listas if l.name.upper() in ['EM ANDAMENTO', 'DOING']]
    elif status.lower() == "concluido":
        listas_filtradas = [l for l in listas if l.name.upper() in ['CONCLUÍDO', 'CONCLUIDO', 'DONE']]
    else:
        listas_filtradas = listas

    tarefas = []

    for lista in listas_filtradas:
        cards = lista.list_cards()
        for card in cards:
            tarefas.append({
                "nome": card.name,
                "descricao": card.desc,
                "vencimento": card.due,
                "status": lista.name,
                "id": card.id
            })
    
    return tarefas

def mudar_status_tarefa(nome_da_task: str, novo_status: str):
    """
    Move uma tarefa no Trello entre listas.

    Args:
        nome_da_task (str): Nome exato do card
        novo_status (str): "a fazer", "em andamento" ou "concluido"
    """

    try:
        client = TrelloClient(
            api_key=API_KEY,
            api_secret=API_SECRET,
            token=TOKEN
        )

        boards = client.list_boards()
        meu_board = next((b for b in boards if b.name == 'DIO'), None)

        if not meu_board:
            return {
                "status": "error",
                "mensagem": "Board 'DIO' não encontrado"
            }

        listas = meu_board.list_lists()

        # Mapeamento de status
        status_map = {
            "a fazer": ["A FAZER", "TO DO", "TODO"],
            "em andamento": ["EM ANDAMENTO", "DOING"],
            "concluido": ["CONCLUÍDO", "CONCLUIDO", "DONE"]
        }

        status_normalizado = novo_status.lower()

        if status_normalizado not in status_map:
            return {
                "status": "error",
                "mensagem": "Status inválido. Use: 'a fazer', 'em andamento' ou 'concluido'"
            }

        # Encontrar lista de destino
        lista_destino = next(
            (l for l in listas if l.name.upper() in status_map[status_normalizado]),
            None
        )

        if not lista_destino:
            return {
                "status": "error",
                "mensagem": f"Lista de destino para '{novo_status}' não encontrada"
            }

        # Buscar card em todas as listas
        card_encontrado = None
        lista_origem = None

        for lista in listas:
            cards = lista.list_cards()
            card_encontrado = next(
                (c for c in cards if c.name.strip().lower() == nome_da_task.strip().lower()),
                None
            )
            if card_encontrado:
                lista_origem = lista
                break

        if not card_encontrado:
            return {
                "status": "error",
                "mensagem": f"Card '{nome_da_task}' não encontrado"
            }

        # Evita mover se já estiver na lista correta
        if lista_origem.id == lista_destino.id:
            return {
                "status": "success",
                "mensagem": f"A tarefa '{nome_da_task}' já está em '{lista_destino.name}'"
            }

        # Move o card
        card_encontrado.change_list(lista_destino.id)

        return {
            "status": "success",
            "mensagem": f"'{nome_da_task}' movida de '{lista_origem.name}' para '{lista_destino.name}'"
        }

    except Exception as e:
        return {
            "status": "error",
            "mensagem": f"Erro ao mover tarefa: {str(e)}"
        }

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
     tools=[get_temporal_context, adicionar_tarefa, listar_tarefas, mudar_status_tarefa],
)

from datetime import datetime
from agenttaskmanager.services.trello_service import TrelloService

service = TrelloService()


def get_temporal_context() -> str:
    """Retorna data e hora atual formatada."""
    return datetime.now().strftime('%Y/%m/%d %H:%M:%S')


def adicionar_tarefa(nome: str, descricao: str, due_date: str):
    """Adiciona uma tarefa no Trello."""
    service.add_task(nome, descricao, due_date)


def listar_tarefas(status: str = "todas"):
    """Lista tarefas com filtro opcional."""
    return service.list_tasks(status)


def mudar_status_tarefa(nome: str, novo_status: str):
    """Move tarefa entre listas."""
    return service.move_task(nome, novo_status)
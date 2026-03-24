from typing import List, Dict, Optional
from agenttaskmanager.trello_client import get_trello_client
from agenttaskmanager.config import Settings


class TrelloService:
    """Camada de serviço responsável por interagir com o Trello."""

    def __init__(self):
        self.client = get_trello_client()
        self.board = self._get_board()

    def _get_board(self):
        boards = self.client.list_boards()
        board = next((b for b in boards if b.name == Settings.BOARD_NAME), None)

        if not board:
            raise ValueError(f"Board '{Settings.BOARD_NAME}' não encontrado")

        return board

    def _get_lists(self):
        return self.board.list_lists()

    def _find_list_by_status(self, status: str):
        status_map = {
            "a fazer": ["A FAZER", "TO DO", "TODO"],
            "em andamento": ["EM ANDAMENTO", "DOING"],
            "concluido": ["CONCLUÍDO", "CONCLUIDO", "DONE"]
        }

        return next(
            (l for l in self._get_lists()
             if l.name.upper() in status_map.get(status.lower(), [])),
            None
        )

    def add_task(self, name: str, desc: str, due_date: str) -> None:
        lista = self._find_list_by_status("a fazer")

        if not lista:
            raise ValueError("Lista 'A Fazer' não encontrada")

        lista.add_card(name=name, desc=desc, due=due_date)

    def list_tasks(self, status: str = "todas") -> List[Dict]:
        listas = self._get_lists()

        if status != "todas":
            lista_filtrada = self._find_list_by_status(status)
            listas = [lista_filtrada] if lista_filtrada else []

        tarefas = []

        for lista in listas:
            for card in lista.list_cards():
                tarefas.append({
                    "nome": card.name,
                    "descricao": card.desc,
                    "vencimento": card.due,
                    "status": lista.name,
                    "id": card.id
                })

        return tarefas

    def move_task(self, task_name: str, new_status: str) -> Dict:
        listas = self._get_lists()

        lista_destino = self._find_list_by_status(new_status)

        if not lista_destino:
            return {"status": "error", "mensagem": "Lista destino não encontrada"}

        for lista in listas:
            for card in lista.list_cards():
                if card.name.strip().lower() == task_name.strip().lower():

                    if lista.id == lista_destino.id:
                        return {
                            "status": "success",
                            "mensagem": f"Tarefa já está em '{lista_destino.name}'"
                        }

                    card.change_list(lista_destino.id)

                    return {
                        "status": "success",
                        "mensagem": f"Movida para '{lista_destino.name}'"
                    }

        return {"status": "error", "mensagem": "Tarefa não encontrada"}
from trello import TrelloClient
from agenttaskmanager.config import Settings


def get_trello_client() -> TrelloClient:
    """Cria e retorna uma instância do cliente do Trello."""
    return TrelloClient(
        api_key=Settings.TRELLO_API_KEY,
        api_secret=Settings.TRELLO_API_SECRET,
        token=Settings.TRELLO_TOKEN
    )
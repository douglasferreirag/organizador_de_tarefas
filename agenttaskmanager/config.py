import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Gerencia variáveis de ambiente da aplicação."""

    TRELLO_API_KEY: str = os.getenv("TRELLO_API_KEY")
    TRELLO_API_SECRET: str = os.getenv("TRELLO_API_SECRET")
    TRELLO_TOKEN: str = os.getenv("TRELLO_TOKEN")

    BOARD_NAME: str = "DIO"
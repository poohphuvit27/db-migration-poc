import os

from dotenv import find_dotenv, load_dotenv

load_dotenv(find_dotenv())


class Appconfig:
    def __init__(self):
        self.db_uri = os.getenv("DB_URI")

    def get_database_config(self):
        return {
            "db_uri": self.db_uri,
        }


def load_config():
    config = Appconfig()
    return config

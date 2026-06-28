from dataclasses import dataclass
from dotenv import load_dotenv
import os

@dataclass(frozen=True)
class AppSettings:
    app_port: int
    mongo_connection_string: str
    mongo_databse_name: str
    mongo_product_collection: str

class AppSettingsBuilder:
    def __init__(self):
        load_dotenv()
        self._app_port = 8888
        self._mongo_connection_string = "mongodb://localhost:27017"
        self._mongo_database_name = "bps_db"
        self._mongo_product_collection = "products"

    def from_env(self):
        self._app_port = int(os.getenv("APP_PORT", self._app_port))
        self._mongo_connection_string = os.getenv(
            "MONGO_CONNECTION_STRING",
            self._mongo_connection_string
            )
        self._mongo_database_name = os.getenv(
            "MONGO_DATABASE_NAME",
            self._mongo_database_name
        )
        self._mongo_product_collection = os.getenv(
            "MONGO_PRODUCT_COLLECTION",
            self._mongo_product_collection
        )
        return self
    
    def build(self) -> AppSettings:
        return AppSettings(
            app_port=self._app_port,
            mongo_connection_string=self._mongo_connection_string,
            mongo_databse_name=self._mongo_database_name,
            mongo_product_collection=self._mongo_product_collection
        )
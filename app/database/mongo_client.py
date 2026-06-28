from motor.motor_tornado import MotorClient
from app.config.settings import AppSettings

class MongoDatabaseSingleton:
    _instance = None

    def __new__(cls, settings: AppSettings):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._client = MotorClient(settings.mongo_connection_string)
            cls._instance._database = cls._instance._client[settings.mongo_databse_name]
        return cls._instance
    
    @property
    def database(self):
        return self._database
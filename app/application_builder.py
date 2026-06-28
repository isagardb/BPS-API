import tornado.web

from app.config.settings import AppSettingsBuilder
from app.database.mongo_client import MongoDatabaseSingleton
from app.repositories.product_repository import ProductRepository
from app.services.product_service import ProductService
from app.routes import get_routes


class TornadoApplicationBuilder:

    def __init__(self):
        self._settings = None
        self._database = None
        self._product_repository = None
        self._product_service = None

    def add_settings(self):
        self._settings = AppSettingsBuilder().from_env().build()
        return self
    
    def add_database(self):
        mongo_singleton = MongoDatabaseSingleton(self._settings)
        self._database = mongo_singleton.database
        return self
    
    def add_repositories(self):
        self._product_repository = ProductRepository(
            database=self._database,
            collection_name=self._settings.mongo_product_collection
        )
        return self
    
    def add_services(self):
        self._product_service = ProductService(self._product_repository)
        return self
    
    def build(self):
        routes = get_routes(self._product_service)

        app = tornado.web.Application(
            routes,
            debug=True
        )

        return app, self._settings
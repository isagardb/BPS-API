from app.handlers.product_handler import ProductHandler
from app.services.product_service import IProductService

def get_routes(product_service: IProductService):
    return [
        (r"/api/product", ProductHandler, dict(product_service=product_service)),
        (r"/api/product/([a-fA-F0-9]{24})", ProductHandler, dict(product_service=product_service))
    ]
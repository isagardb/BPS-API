from abc import ABC, abstractmethod
from typing import List, Optional
from app.models.product import Product
from app.repositories.product_repository import IProductRepository


class IProductService(ABC):

    @abstractmethod
    async def get_all_products(self) -> List[Product]:
        pass

    @abstractmethod
    async def get_product_by_id(self, product_id: str) -> Optional[Product]:
        pass

    @abstractmethod
    async def create_product(self, product: Product) -> Product:
        pass

    @abstractmethod
    async def update_product(self,product_id: str,  product: Product) -> Optional[Product]:
        pass

    @abstractmethod
    async def delete_product(self, product_id: str) -> bool:
        pass

class ProductService(IProductService):

    def __init__(self, product_repository: IProductRepository):
        self.product_repository = product_repository

    async def get_all_products(self) -> List[Product]:
        return await self.product_repository.get_all()
    
    async def get_product_by_id(self, product_id):
        return await self.product_repository.get_by_id(product_id)
    
    async def create_product(self, product: Product) -> Product:
        self._validate_product(product)
        return await self.product_repository.create(product)
    
    async def update_product(self, product_id: str, product: Product) -> Optional[Product]:
        self._validate_product(product)
        return await self.product_repository.update(product_id, product)
    
    async def delete_product(self, product_id: str) -> bool:
        return await self.product_repository.delete(product_id)

    def _validate_product(self, product: Product):
        if not product.product_name_en:
            raise ValueError("Product English name is required")
        
        if product.product_price < 0:
            raise ValueError("Product price cannot be negative")
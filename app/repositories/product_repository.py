from abc import ABC, abstractmethod
from typing import List, Optional
from bson import ObjectId
from app.models.product import Product

class IProductRepository(ABC):

    @abstractmethod
    async def get_all(self) -> List[Product]:
        pass

    @abstractmethod
    async def get_by_id(self, product_id: str) -> Optional[Product]:
        pass

    @abstractmethod
    async def create(self, product: Product) -> Product:
        pass

    @abstractmethod
    async def update(self, product_id: str, product: Product) -> Optional[Product]:
        pass

    @abstractmethod
    async def delete(self, product_id: str) -> bool:
        pass

class ProductRepository(IProductRepository):

    def __init__(self, database, collection_name: str):
        self.collection = database[collection_name]

    async def get_all(self) -> List[Product]:
        cursor = self.collection.find({})
        products = []

        async for document in cursor:
            products.append(Product.from_dict(document))

        return products
    
    async def get_by_id(self, product_id: str) -> Optional[Product]:
        if not ObjectId.is_valid(product_id):
            return None
        
        document = await self.collection.find_one({"_id": ObjectId(product_id)})

        if not document:
            return None
        
        return Product.from_dict(document)
    
    async def create(self, product: Product) -> Product:
        data = product.to_mongo()
        data.pop("_id", None)

        result = await self.collection.insert_one(data)
        product.id = str(result.inserted_id)

        return product
    
    async def update(self, product_id: str, product: Product) -> Optional[Product]:
        if not ObjectId.is_valid(product):
            return None
        
        update_data = product.to_mongo()
        update_data.pop("_id", None)

        result = await self.collection.find_one_and_update(
            {"_id": ObjectId(product_id)},
            {"$set": update_data},
            return_document = True
        )

        if not result:
            return None
        
        return Product.from_dict(result)
    
    async def delete(self, prodcut_id: str) -> bool:
        if not ObjectId.is_valid(prodcut_id):
            return False
        
        result = await self.collection.delete_one({"_id": ObjectId(prodcut_id)})

        return result.deleted_count > 0
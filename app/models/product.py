from dataclasses import dataclass
from datetime import datetime
from typing import Optional, Dict, Any
from bson import ObjectId


@dataclass
class Product:
    id: Optional[str]
    category: str
    measure_in: str
    product_image: str
    product_name_en: str
    product_name_kn: str
    product_price: float
    added_date: datetime
    version: int = 0

    @staticmethod
    def from_dict(data: Dict[str, Any]) -> "Product":
        return Product(
            id=str(data.get("_id")) if data.get("_id") else data.get("id"),
            category=data.get("category", ""),
            measure_in=data.get("measureIn", ""),
            product_image=data.get("productImage", ""),
            product_name_en=data.get("productName_en", ""),
            product_name_kn=data.get("productName_kn", ""),
            product_price=float(data.get("productPrice", 0)),
            added_date=data.get("addedDate", datetime.utcnow()),
            version=int(data.get("__v", 0))
        )
    
    def to_mongo(self) -> Dict[str, Any]:
        data = {
            "category": self.category,
            "measureIn": self.measure_in,
            "productImage": self.product_image,
            "productName_en": self.product_name_en,
            "productName_kn": self.product_name_kn,
            "productPrice": self.product_price,
            "addedDate": self.added_date,
            "__v": self.version
        }

        if self.id:
            data["_id"] = ObjectId(self.id)

        return data
    
    def to_response(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "category": self.category,
            "measureIn": self.measure_in,
            "productImage": self.product_image,
            "productName_en": self.product_name_en,
            "productName_kn": self.product_name_kn,
            "productPrice": self.product_price,
            "addedDate": self.added_date.isoformat(),
            "__v": self.version
        }
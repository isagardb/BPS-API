from datetime import datetime
from app.models.product import Product

class ProductBuilder:
    def __init__(self):
        self._id = None
        self._category = ""
        self._measure_in = ""
        self._product_image = ""
        self._product_name_en = ""
        self._product_name_kn = ""
        self._product_price = 0
        self._added_date = datetime.utcnow()
        self._version = 0

    def from_request(self, data: dict):
        self._category = data.get("category", "")
        self._measure_in = data.get("measureIn", "")
        self._product_image = data.get("productImage", "")
        self._product_name_en = data.get("productName_en", "")
        self._product_name_kn = data.get("productName_kn", "")
        self._product_price = float(data.get("productPrice", 0))
        return self
    
    def with_id(self, product_id: str):
        self._id = product_id
        return self
    
    def build(self) -> "Product":
        return Product(
            id=self._id,
            category=self._category,
            measure_in=self._measure_in,
            product_image=self._product_image,
            product_name_en=self._product_name_en,
            product_name_kn=self._product_name_kn,
            product_price=self._product_price,
            added_date=self._added_date,
            version=self._version
        )
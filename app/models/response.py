from dataclasses import dataclass
from typing import Any, Optional


@dataclass
class ApiResponse:
    statusCode: int
    message: str
    product: Optional[Any] = None
    products: Optional[Any] = None

    def to_dict(self):
        response = {
            "statusCode": self.statusCode,
            "message": self.message
        }

        if self.product is not None:
            response["product"] = self.product

        if self.products is not None:
            response["products"] = self.products

        return response
from app.handlers.base_handler import BaseHandler
from app.builders.product_builder import ProductBuilder
from app.models.response import ApiResponse
from app.services.product_service import IProductService


class ProductHandler(BaseHandler):

    def initialize(self, product_service: IProductService):
        self.product_service = product_service

    async def get(self, product_id=None):
        if product_id:
            product = await self.product_service.get_product_by_id(product_id)

            if not product:
                response = ApiResponse(
                    statusCode=404,
                    message="Product not found"
                )

                return self.write_json(404, response.to_dict())
            
            response = ApiResponse(
                statusCode=200,
                message="Product fetched successfully",
                product=product.to_response()
            )
            return self.write_json(200, response.to_dict())
        
        products = await self.product_service.get_all_products()

        response = ApiResponse(
            statusCode=200,
            message="Products fetched successfully",
            products=[product.to_response() for product in products]
        )

        return self.write_json(200, response.to_dict())
    
    async def post(self):
        try:

            body = self.get_json_body()
            product = ProductBuilder().from_request(body).build()
            create_product = await self.product_service.create_product(product)

            response = ApiResponse(
                statusCode=200,
                message="Product created successfully",
                product=create_product.to_response()
            )

            return self.write_json(201, response.to_dict())

        except ValueError as error:
            response = ApiResponse(
                statusCode=400,
                message=str(error)
            )
            return self.write_json(400, response.to_dict())
    
    async def patch(self, product_id):
        try:
            body = self.get_json_body()
            product = ProductBuilder().from_request(body).with_id(product_id).build()

            update_product = await self.product_service.update_product(
                product_id,
                product
            )

            if not update_product:
                response = ApiResponse(
                    statusCode=404,
                    message="Product not found"
                )
                return self.write_json(404, response.to_dict())
            
            response = ApiResponse(
                statusCode=200,
                message="Product updated successfully",
                product=update_product.to_response()
            )

            return self.write_json(200, response.to_dict())

        except ValueError as error:
            response = ApiResponse(
                statusCode=400,
                message=str(error)
            )
            return self.write_json(400, response.to_dict())
        
    async def delete(self, product_id):
        deleted = await self.product_service.delete_product(product_id)

        if not deleted:
            response = ApiResponse(
                statusCode=404,
                message="Product not found"
            )
            return self.write_json(404, response.to_dict())

        response = ApiResponse(
            statusCode=200,
            message="Product deleted successfully"
        )

        return self.write_json(200, response.to_dict())
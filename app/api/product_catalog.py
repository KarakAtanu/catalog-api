from fastapi import APIRouter, Response

productCatalogRouter = APIRouter()

products = [{
    "id": 1,
    "name": "Sample Product",
    "price": 9.99
},
{
    "id": 2,
    "name": "Another Product",
    "price": 19.99
}]

@productCatalogRouter.get("/api/products")
def get_products(response: Response):
    response.status_code = 200
    return {"products": products}
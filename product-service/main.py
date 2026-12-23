from fastapi import FastAPI

app = FastAPI(title="Product Service")

products = products = [
    {
        "id": 1,
        "name": "Laptop",
        "category": "Electronics",
        "price": 50000
    },
    {
        "id": 2,
        "name": "Keyboard",
        "category": "Electronics",
        "price": 1500
    },
    {
        "id": 3,
        "name": "Shoes",
        "category": "Clothing",
        "price": 20000
    }
]

@app.get('/health')
def health_check():
    return {'status':'Product Service is Running'}

@app.get('/products')
def get_products():
    return products

@app.get('/products/{product_id}')
def get_product(product_id:int):
    for product in products:
        if product['id'] == product_id:
            return product

    return {"message": "Product not found"}

@app.get('/products/category/{category}')
def get_products_by_category(category:str):
    result = []
    for product in products:
        if product['category'] == category:
            result.append(product)

    return result
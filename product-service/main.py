from fastapi import FastAPI

app = FastAPI(title="Product Service")

products = products = [
    {
        "id": 1,
        "name": "Laptop",
        "price": 50000
    },
    {
        "id": 2,
        "name": "Keyboard",
        "price": 1500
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
from fastapi import FastAPI
import httpx

app = FastAPI(title="Product Service")

@app.get('/get-products')
def get_poducts():
    response = httpx.get('http://127.0.0.1:8001/products')

    return response.json()
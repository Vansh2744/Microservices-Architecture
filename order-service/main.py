from fastapi import FastAPI, HTTPException
import httpx
from pydantic import BaseModel

app = FastAPI(title="Product Service")

orders = []

PRODUCT_SERVICE_URL = 'http://127.0.0.1:8001'
USER_SERVICE_URL = 'http://127.0.0.1:8002'

class OrderCreate(BaseModel):
    user_id: int
    product_id: int
    quantity: int

@app.get('/health')
def health_check():
    return {'status':'Order Service is Running'}

@app.post('/orders', status_code=201)
def create_order(order: OrderCreate):
    try:
        user_response = httpx.get(
            f'{USER_SERVICE_URL}/users/{order.user_id}',
            timeout=5.0
            )

        user_response.raise_for_status()
        user = user_response.json()
    except httpx.HTTPStatusError as exc:
        if exc.response.status_code == 404:
            raise HTTPException(
                status_code=404,
                detail="User does not exist"
            )

        raise HTTPException(
            status_code=502,
            detail="User Service returned an error"
        )

    except httpx.RequestError:
        raise HTTPException(
            status_code=503,
            detail="User Service is unavailable"
        )

    try:
        product_response = httpx.get(
            f'{PRODUCT_SERVICE_URL}/products/{order.product_id}',
            timeout=5.0
            )
        product_response.raise_for_status()
        product = product_response.json()
    except httpx.HTTPStatusError as exc:
        if exc.response.status_code == 404:
            raise HTTPException(
                status_code=404,
                detail="Product does not exist"
            )

        raise HTTPException(
            status_code=502,
            detail="Product Service returned an error"
        )

    except httpx.RequestError:
        raise HTTPException(
            status_code=503,
            detail="Product Service is unavailable"
        )

    total_price = product['price'] * order.quantity

    new_order = {
        'id': len(orders)+1,
        'user_id': user['id'],
        'product_id': product['id'],
        'quantity': order.quantity,
        'total_price': total_price,
        'status': 'created'
    }

    orders.append(new_order)

    return new_order

@app.get('/orders')
def get_orders():
    return orders
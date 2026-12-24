from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr

app = FastAPI(title="User Service")

users = [
    {
        'id':1,
        'name':'Vansh',
        'email':'vansh@gmail.com',
        'age':23
    },
    {
        'id':2,
        'name':'Aman',
        'email':'aman@gmail.com',
        'age':23
    },
    {
        'id':3,
        'name':'Rahul',
        'email':'rahul@gmail.com',
        'age':20
    }
]

class User(BaseModel):
    name: str
    email: EmailStr
    age: int

@app.get('/health')
def health_check():
    return {'status':'User Service is Running'}

@app.post('/users')
def create(user:User):
    users.append({
        'id':int(len(users)+1),
        'name':user.name,
        'email':user.email,
        'age':user.age
    })

    return {'message':'User Created'}

@app.get('/users')
def get_users():
    return users

@app.get('/users/{user_id}')
def get_user(user_id:int):
    for user in users:
        if user['id'] == user_id:
            return user

    raise HTTPException(status_code=404, detail="User not found")
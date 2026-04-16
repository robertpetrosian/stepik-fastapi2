from pyexpat.errors import messages
import models
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get('/users')
async def getuser(u : models.User):
    def adult(u):
        return u.age >= 18
    return {"name" : u.name, "age":u.age, "is_adult": adult(u)}

@app.post('/users')
async def postuser(u:models.User):
    msg=f"User with name {u.name} {u.age} years old"
    return msg

# building a server and usage of GET, fetching all data
from fastapi import FastAPI
from models import product

app = FastAPI()

products = [
    product(id=42, name="Keyboard", description="Mechanical keyboard",price=75, quantity=30),
    product(id=7, name="Monitor", description="27-inch 4K monitor",price=299,quantity= 15),
]


@app.get("/")
def greet():
    return "Welcome to my homepage"


@app.get("/products")
def get_all_product():
    return products


# 1. Get an individual product using a fixed path
@app.get("/product/1")
def get_by_id():
    return products[0]


# This is a fixed route and always returns the first list item.
# It does not search using the product's actual ID.


# 2. Dynamic path using the list index
@app.get("/product/dy/{id}")
def get_by_id_dy(id: int):
    return products[id - 1]


# This works by list position, not actual product ID.
# It can fail if the requested position is outside the list.

# 3. Dynamic path using the actual product ID
@app.get("/product/{id}")
def get_product_by_id(id: int):
    for product in products:
        if product.id == id:
            return product

    return f"Product {id}: Not Found"


# The loop checks each product's actual ID.
# If no product matches, the not-found message is returned.

#Update list but put command
@app.put("/products")
def update_product(id:int,Product:product):
    for i in range(len(products)):
        if products[i].id==id:
            products[i]=Product
            return "Product added successfully"
    return "Product not found"

#Deleting a product using its ID
@app.delete("/products")
def delete_product(id:int):
    for i in range(len(products)):
        if products[i].id==id:
            del products[i]
            return "Product deleted successfully"
    return "Product not found"

#Response model 
#Notes line 214

from pydantic import BaseModel

class User(BaseModel):
    name:str
    age:int
    password:str #Password cannot be sent to client directly

class UserResponse(BaseModel):
    name:str
    age:int #We are not going to send password

@app.get("/user",response_model=UserResponse)
def get_user():
    return{
        "name":"Bharath",
        "age":19,
        "password":"12345"
    }

#Using source codes from 223 in notes
from fastapi import FastAPI,status,HTTPException
app=FastAPI()

@app.post("/create_user",status_code=status.HTTP_201_CREATED)
def create_user():
    return{
        "message":"User Created"
    }

#Custom responses
@app.get("/get_user")
def get_user():
    return{
        "status":"Success",
        "message":"User Fetched",
        "data":{
            "name":"Bharath"
        }
    }

#Exception Handling
@app.get("/get_user/{user_id}")
def get_users(user_id:int):
    if user_id != 1:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    return{
        "Id":1,
        "name":"Bharath"
    }



#CustomException from 415
from fastapi import FastAPI,HTTPException,Request
from fastapi.responses import JSONResponse


app=FastAPI()
class UserNotFoundException(Exception):
    def __init__(self,name:str):
        self.name=name
#Global error handler
@app.exception_handler(UserNotFoundException)
def user_not_found_handler(request:Request,exc:UserNotFoundException):
    return JSONResponse(
        status_code=404,
        content={
            "status":"error",
            "message":f"User {exc.name} not found"
        }
    )

@app.get("/user/{user_id}")
def get_user(name:str):
    if name=="Bharath":
        return {
            "name":"Bharath"
        }
    raise UserNotFoundException(name)



# building a server and usage of GET, fetching all data

from fastapi import FastAPI,Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from database import SessionLocal, get_db,engine
from models import Product
import database_models

app = FastAPI()

database_models.Base.metadata.create_all(bind=engine)

products = [
    Product(id=42, name="Keyboard", description="Mechanical keyboard", price=75, quantity=30),
    Product(id=7, name="Monitor", description="27-inch 4K monitor", price=299, quantity=15),
    Product(id=13, name="Mouse", description="Wireless optical mouse", price=25, quantity=50),
    Product(id=18, name="Laptop", description="15-inch laptop with 16GB RAM", price=899, quantity=12),
    Product(id=23, name="Headphones", description="Noise-cancelling headphones", price=120, quantity=20),
    Product(id=31, name="Webcam", description="1080p HD webcam", price=45, quantity=35),
    Product(id=36, name="USB Hub", description="7-port USB-C hub", price=35, quantity=40),
    Product(id=49, name="Microphone", description="USB condenser microphone", price=85, quantity=18),
    Product(id=55, name="SSD", description="1TB external SSD", price=110, quantity=25),
    Product(id=62, name="Keyboard Stand", description="Adjustable laptop stand", price=30, quantity=22),
    Product(id=71, name="Speaker", description="Bluetooth portable speaker", price=65, quantity=28),
    Product(id=84, name="Mouse Pad", description="Extended gaming mouse pad", price=15, quantity=60),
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
def update_product(id:int,Product:Product):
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

#Continuing from telusko
@app.get("/db.check")
def db_check(db:Session=Depends(get_db)): #Using dependency injection
    db.execute(text("SELECT 1"))

    return{
        "message":"Neon database connected successfully"
    }

#Creating columns in our database from pydantic model

def init_db():
    db=SessionLocal()
    count=db.query(database_models.product).count

    if count==0:
        for product in products:
            db.add(database_models.product(**product.model_dump()))
        db.commit()

init_db()

#Dependency injection
#It is already tought by Chatgpt and it present in database.py and we have imported and used it also
@app.get("/products") #Getting all the products from database using dependency injection
def get_all_product(db:Session=Depends(get_db)):
    count=db.query(database_models.product).count()
    db_products=db.query(database_models.product).all()
    return{
        "Total_products":count,
        "products":db_products
    }

@app.get("/product/dy/{id}") #Getting specific products from database using dependency injection
def get_by_id_dy(id: int,db:Session=Depends(get_db)):
    db_product=db.query(database_models.product).filter(database_models.product.id==id).first()

    #above query will fetch one product which matches the id which the dynamic id and if there are multiple data fetches the first product

    if db_product:
        return db_product
    raise HTTPException(
        status_code=404,
        detail=f"id with {db_product} product not found"
    )
#Using post feature and adding data to the database
@app.post("/product")
def post_product(product:Product,db:Session=Depends(get_db)):
    db.add(database_models.product(**product.model_dump()))
    db.commit()
    return product

#Updating product in the database
@app.put("/product/{id}")
def update_product(id:int,product:Product,db:Session=Depends(get_db)):
    db_product=db.query(database_models.product).filter(database_models.product.id==id).first()
    if db_product:
        db_product.name=product.name
        db_product.description=product.description
        db_product.price=product.price
        db_product.quantity=product.quantity
        db.commit()
        return "Product updated!"
    else:
        raise HTTPException(
                status_code=404,
                detail=f"id with {db_product} product not found"
            )
#Deleting a product 
@app.delete("/products")
def delete_product(id:int,db:Session=Depends(get_db)):
    db_product=db.query(database_models.product).filter(database_models.product.id==id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
    else:
        raise HTTPException(
                    status_code=404,
                    detail=f"id with {db_product} product not found"
                )

    
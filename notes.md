# FastAPI GET Requests — Learning Notes

> Learning how to create GET endpoints and retrieve product data using FastAPI.

## 1. Creating the server

In `main.py`:

```python
from fastapi import FastAPI
from models import product

app = FastAPI()
```

- `FastAPI` is used to create the application.
- `product` is imported from `models.py`.
- `app = FastAPI()` creates the application instance.

## 2. Product data

The `products` list contains multiple product objects.

Each product has:

- ID
- Name
- Description
- Price
- Quantity

**Important:** Product IDs are not in sequential order. For example, the first product has ID `42`, but its list index is `0`.

## 3. GET — Homepage

In `main.py`, find `greet()`.

```python
@app.get("/")
def greet():
    return "Welcome to my homepage"
```

- `@app.get("/")` creates a GET endpoint for the homepage.
- The function returns a welcome message.

URL: `/`

## 4. GET — Fetch all products

In `main.py`, find `get_all_product()`.

```python
@app.get("/products")
def get_all_product():
    return products
```

This endpoint returns the entire product list.

URL: `/products`

## 5. Fixed path — Fetch one list item

In `main.py`, find `get_by_id()`.

```python
@app.get("/product/1")
def get_by_id():
    return products[0]
```

- The URL is fixed.
- `products[0]` returns the first item in the list.
- It does not search for the product whose actual ID is `1`.

This approach is useful for understanding a basic endpoint, but it is not a flexible ID-based lookup.

## 6. Dynamic path — Using a list index

In `main.py`, find `get_by_id_dy()`.

```python
@app.get("/product/dy/{id}")
def get_by_id_dy(id: int):
    return products[id - 1]
```

- `{id}` is a path parameter.
- `id: int` tells FastAPI to treat the parameter as an integer.
- `id - 1` converts a one-based position into a zero-based Python list index.

Example:

- `/product/dy/1` returns the first item.
- `/product/dy/2` returns the second item.

**Limitation:** This uses the list position, not the actual product ID. An invalid position can cause an error.

## 7. Dynamic path — Searching by actual product ID

In `main.py`, find `get_product_by_id()`.

```python
@app.get("/product/{id}")
def get_product_by_id(id: int):
    for product in products:
        if product.id == id:
            return product

    return f"Product {id}: Not Found"
```

How it works:

1. The loop visits each product in the list.
2. `product.id == id` compares the actual product ID with the requested ID.
3. If a match is found, that product is returned.
4. If no match is found, the not-found message is returned.

Examples:

- `/product/42` returns the Keyboard.
- `/product/7` returns the Monitor.
- `/product/999` returns a not-found message.

In a production API, use an HTTP 404 response for a missing product.

## 8. Why are the paths different?

The fixed route is `/product/1`.

The index-based route is `/product/dy/{id}`.

The actual-ID route is `/product/{id}`.

The `dy` segment keeps the index experiment separate from the actual-ID route.

## 9. Running the application

From the folder containing `main.py`, run:

```powershell
python -m uvicorn main:app --reload
```

Open these URLs:

- Homepage: `http://127.0.0.1:8000/`
- All products: `http://127.0.0.1:8000/products`
- API testing: `http://127.0.0.1:8000/docs`

## Key takeaway

**List index and product ID are different things.**

- Index identifies an item's position in a list.
- ID identifies the product itself.
- Searching by the actual ID works even when IDs are non-sequential.

10. PUT — Update a Product

@app.put("/products")
def update_product(id: int, Product: product):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = Product
            return "Product updated successfully"

    return "Product not found"

- "@app.put()" — Updates an existing product.
- "id: int" — Receives the product ID through a query parameter.
- "Product: product" — Receives new product details in the request body.
- "products[i].id == id" — Checks whether the product ID matches.
- "products[i] = Product" — Replaces the entire product.
- "return" — Stops function execution.
- If no match is found, returns ""Product not found"".

11. DELETE — Delete a Product

@app.delete("/products")
def delete_product(id: int):
    for i in range(len(products)):
        if products[i].id == id:
            del products[i]
            return "Product deleted successfully"

    return "Product not found"

- "@app.delete()" — Deletes an existing product.
- "id: int" — Receives the product ID.
- "products[i].id == id" — Checks whether the product exists.
- "del products[i]" — Removes the product from the list.
- If no match is found, returns ""Product not found"".

3. Important Concepts

- "products" — List containing product objects.
- "products[i]" — Accesses a product using its index.
- "products[i].id" — Accesses the product's ID.
- "range(len(products))" — Generates the list indexes.
- "return" — Immediately exits the function.
- In-memory list: Data is lost when the server restarts.

Quick Revision

Method| Purpose
GET| Retrieve data
POST| Add data
PUT| Update/replace data
DELETE| Remove data

#Concept of Response model 
#Code in from 76
Response model is the model which we return the client

Request model-what client is giving
Responce model-what is returned to client

We can hide sensitive data's like password and all and then return it 

## 1. Using Status Codes from 95 in main.py

HTTP status codes tell the client whether an API request was successful or encountered an issue.

FastAPI provides the `status` module to use predefined HTTP status codes.

### Example

```python
from fastapi import FastAPI, status

app = FastAPI()

@app.post("/create_user", status_code=status.HTTP_201_CREATED)
def create_user():
    return {
        "message": "User Created"
    }
```

### Explanation

- `status` – Provides predefined HTTP status codes.
- `@app.post()` – Defines a POST endpoint.
- `status_code` – Specifies which HTTP status code should be returned.
- `HTTP_201_CREATED` – Indicates that a new resource has been successfully created.

### Common HTTP Status Codes

| Status Code | Meaning | Usage |
|---|---|---|
| 200 | OK | Successful request |
| 201 | Created | New resource created |
| 204 | No Content | Successful request without response body |
| 400 | Bad Request | Invalid client request |
| 401 | Unauthorized | Authentication required |
| 403 | Forbidden | Access not allowed |
| 404 | Not Found | Resource doesn't exist |
| 500 | Internal Server Error | Server-side error |

**Remember:** GET usually uses 200, while POST that creates a resource commonly uses 201.

---

## 2. Custom Responses

We can customize API responses by returning dictionaries containing meaningful information.

### Example

```python
@app.get("/get_user")
def get_user():
    return {
        "status": "Success",
        "message": "User Fetched",
        "data": {
            "name": "Bharath"
        }
    }
```

### Explanation

Here, we are returning a structured response instead of just returning the user's name.

- `status` – Describes the result of the operation.
- `message` – Provides information about what happened.
- `data` – Contains the actual user information.

### Expected JSON Response

```json
{
    "status": "Success",
    "message": "User Fetched",
    "data": {
        "name": "Bharath"
    }
}
```

**Why is this useful?**

A structured response makes APIs easier to understand and helps frontend developers process the returned information.

---

## 3. Exception Handling

Exception handling allows us to handle errors and return meaningful responses instead of allowing unexpected errors to interrupt our API.

FastAPI provides `HTTPException` for this purpose.

### Example

```python
from fastapi import HTTPException

@app.get("/get_user/{user_id}")
def get_users(user_id: int):

    if user_id != 1:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return {
        "Id": 1,
        "name": "Bharath"
    }
```

### Explanation

**1. Path Parameter**

```python
"/get_user/{user_id}"
```

The `user_id` is a dynamic path parameter.

For example:
- `/get_user/1`
- `/get_user/2`
- `/get_user/10`

**2. Type Validation**

```python
def get_users(user_id: int):
```

FastAPI automatically converts and validates the path parameter as an integer.

**3. Conditional Check**

```python
if user_id != 1:
```

We check whether the requested user ID exists in our example.

**4. Raising an Exception**

```python
raise HTTPException(
    status_code=404,
    detail="User not found"
)
```

- `raise` – Stops normal execution and raises an exception.
- `HTTPException` – Creates an HTTP error response.
- `status_code=404` – Indicates that the requested resource was not found.
- `detail` – Explains the error.

### Expected Responses

**Request:** `/get_user/1`

```json
{
    "Id": 1,
    "name": "Bharath"
}
```

HTTP Status: `200 OK`

**Request:** `/get_user/2`

```json
{
    "detail": "User not found"
}
```

HTTP Status: `404 Not Found`

---

## 4. Important Differences

| Feature | Purpose |
|---|---|
| Status Codes | Indicate the result of an HTTP request |
| Custom Responses | Structure the data returned by an API |
| HTTPException | Handle errors and return appropriate HTTP error responses |

# FastAPI – Custom Exceptions from 213

## 1. Custom Exception
- Allows us to create our own error types.
- Created by inheriting Python's built-in `Exception` class.

```python
class UserNotFoundException(Exception):
    def __init__(self, name: str):
        self.name = name
```

- `self.name = name` stores the user's name in the exception object.

## 2. Global Exception Handler

```python
@app.exception_handler(UserNotFoundException)
def user_not_found_handler(request: Request, exc: UserNotFoundException):
```

- `@app.exception_handler()` registers a handler for a particular exception.
- `request` contains incoming request information.
- `exc` contains the raised exception and its data.

## 3. JSONResponse

```python
return JSONResponse(
    status_code=404,
    content={
        "status": "error",
        "message": f"User {exc.name} not found"
    }
)
```

- `JSONResponse` returns a customized JSON response.
- `status_code=404` indicates that the requested user was not found.
- `exc.name` accesses the name stored in the exception.

## 4. How It Works

```python
raise UserNotFoundException(name)
```

1. User requests an endpoint.
2. If the user is not found, a custom exception is raised.
3. FastAPI calls the registered global exception handler.
4. The handler returns a customized 404 error response.

## HTTPException vs Custom Exception

- **HTTPException:** Directly handles common HTTP errors.
- **Custom Exception:** Creates application-specific errors with customized handling.

### Remember
Custom Exception = Create your own error.

Global Exception Handler = Decide how that error should be returned.

**Today's Topic:** Custom Exceptions and Global Exception Handling.
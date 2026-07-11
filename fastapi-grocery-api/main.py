from fastapi import FastAPI, Path, HTTPException
from pydantic import BaseModel, Field, EmailStr
from typing import Optional, Annotated, List
import json

app = FastAPI(version="1.0", title="Grocery API")

class Products(BaseModel):
    id: Annotated[str, Field(..., description="enter the id of product")]
    name: Annotated[str, Field(..., description="enter the name of product")]
    description: Annotated[str, Field(..., description="Write about product")]
    price: Annotated[float, Field(..., description="enter the amount of price")]
    availability: Annotated[bool, Field(..., description="is it item availabale")]

class RegisterUser(BaseModel):
    user_id: Annotated[int, Field(...,description="id of user")]
    name: str
    email: EmailStr
    password: str

class Cart(BaseModel):
    product_id: Annotated[int, Field(..., description="enter the id of product")]
    product_name: Annotated[str, Field(..., description="enter the name of product")]
    quantity: Annotated[int, Field(...,ge=1, description="quantity of products")]
    unit_price: Annotated[float, Field(...,ge=0, description="per product price")]
    total_price: Annotated[float, Field(...,ge=0, description="total bill")]

class Order(BaseModel):
    order_id: Annotated[int, Field(..., description="enter order id")]
    user_id: Annotated[int,Field(..., description="id of user")]
    items: List[Cart]
    shipping_address: Annotated[str, Field(..., description="enter your address")]

class Update_Products(BaseModel):
    name: Annotated[Optional[str], Field(default=None)]
    availability: Annotated[Optional[bool], Field(default=True)]
    description: Annotated[Optional[str], Field(default=None, ge=0)]
                      
                        # data save in json
            # grocery(product data)
grocery_data = "grocery.json"
def load_data():
    try:
        with open(grocery_data, "r") as f:
            return json.load(f) or {}
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        raise HTTPException(status_code=500, detail="Corrupted grocery data file")
    
def save_data(grocery):
    try:
        with open(grocery_data, "w") as f:
            json.dump(grocery, f, indent=4)
            return True
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to save grocery data: {str(e)}")
            # user data
user_registered = "user.json"
def user_load():
    try:
        with open(user_registered,"r") as f:
            return json.load(f) or {}
    except FileNotFoundError:
        return {}
    
def user_save(user):
    try:
        with open(user_registered, "w") as f:
            json.dump(user, f, indent=4)
            return True
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to save user data: {str(e)}")
    
            # order data
order_data = "order.json"
def load_order():
    try:
        with open(order_data, "r") as f:
            return json.load(f) or {}
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError: 
        raise HTTPException(status_code=500, detail="Corrupted order data file")
    
def save_order(new_order):
    try:
        with open(order_data, "w") as f:
            # return json.dump(new_order, f)  # Error: Returns None, no error handling
            json.dump(new_order, f, indent=4)
            return True
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to save order data: {str(e)}")

            # cart data
cart_data = "cart.json"
def load_cart():
    try:
        with open(cart_data, "r") as f:
            return json.load(f) or {}
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        raise HTTPException(status_code=500, detail="Corrupted cart data file")

def save_cart(new_cart):
    try:
        with open(cart_data, "w") as f:
            json.dump(new_cart, f, indent=4)
            return {}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to save cart data: {str(e)}")


@app.get("/")
def home():
    return {'message': 'Welcome to Fast API Grocery'}

                            #  product endpoint
@app.get("/products")
def all_products():
    data = load_data()
    return data

@app.get("/product/{product_id}")
def product_id(product_id: str = Path(..., description="enter the product Id")):
    data = load_data()
    if product_id not in data:
        raise HTTPException(status_code=404, detail="Product id not found")
    return data[product_id]

@app.post("/product")
def new_product(product:Products):
    data = load_data()
    if product.id in data:
        raise HTTPException(status_code=400, detail="product already exists")
    
    data[product.id] = product.model_dump()
    save_data(data)
    return {'message': "Product added successfully!"}

@app.delete("/product/{product_id}")
def product_del(product_id: str = Path(..., description="enter the id of product to delete")):
    data = load_data()
    if product_id not in data:
        raise HTTPException(status_code=404, detail="product id not found!")
    
    data.pop(product_id)
    save_data(data)
    return {'message': "Product deleted successfully!"}

@app.put("/product/{product_id}")
def product_update(product: Update_Products, 
product_id:str =Path(..., description="enter product id for update")):
    data = load_data()

    if product_id not in data:
        raise HTTPException(status_code=404, detail="product id not found!")
    
    existing_product = data[product_id]

    if product.name is not None:
        existing_product["name"] = product.name

    if product.availability is not None:
        existing_product["availability"] = product.availability

    if product.description is not None:
        existing_product["description"] = product.description
    
    if product.price is not None:
        existing_product["price"] = product.price

    data[product_id] = existing_product
    save_data(data)

    return {'message': "Product updated successfully"}

                                    #  user endpoint
@app.get("/users")
def all_user():
    data = user_load()
    return data

@app.post("/user")
def register_user(user: RegisterUser):
    data = user_load()

    if str(user.user_id) in data:
        raise HTTPException(status_code=400, detail="User already exists")
    
    data[str(user.user_id)] = user.model_dump()
    user_save(data)

    return{'message':"user added successfully!"}

                         # cart endpoint
@app.get("/cart/{cart_id}")
def view_cart(cart_id:str = Path(..., description="Enter the cart ID")):
    data = load_cart()
    if cart_id not in data:
        raise HTTPException(status_code=404, detail="cart not exist")
    return data[cart_id]

@app.post("/cart")
def add_cart(new_item: Cart):
    data = load_cart()

    if str(new_item.product_id) in data:
        raise HTTPException(status_code=400, detail="product already in cart!")
    
    data[str(new_item.product_id)] = new_item.model_dump()
    save_cart(data)
    return {'message': "Item added to cart successfully!"}

@app.delete("/cart/{product_id}")
def del_item(product_id: str = Path(..., description="Product ID to remove from cart")):
    data = load_cart()

    if product_id not in data:
        raise HTTPException(status_code=404, detail="Eithier cart or product id not found!")
    
    data.pop(product_id)
    save_cart(data)
    return {'message': "Item removed from cart successfully!"}

                            #  Order endpoint
@app.get("/order")
def all_order():
    return load_order()

@app.get("/order/{user_id}")
def user_order(user_id: str = Path(..., description="Enter user id to get order")):
    data = load_order()
    if user_id not in data:
        raise HTTPException(status_code=404, detail="user id not in order")
    return data[user_id]

@app.post("/order")
def place_order(new_order: Order):
    data = load_order()

    if str(new_order.user_id) in data:
        raise HTTPException(status_code=400, detail="order already placed!")
    data[str(new_order.user_id)] = new_order.model_dump()
    save_order(data)
    return {'message': "order placed successfully1"}
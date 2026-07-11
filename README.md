# grocery-store-backend-API
A Grocery Store REST API built with FastAPI featuring product, user, cart, and order management using JSON-based storage and modular API design.
---

## Features

### Product Management
- Add a new product
- View all products
- View product by ID
- Update product details
- Delete product

### User Management
- Register new users
- View registered users

### Shopping Cart
- Add products to cart
- View cart items
- Remove products from cart

### Order Management
- Place new orders
- View all orders
- View orders by user

### FastAPI Features
- RESTful API Design
- Request Validation using Pydantic
- Path Parameters
- HTTP Exception Handling
- Automatic Swagger Documentation
- JSON-Based Data Storage

---

## Tech Stack

- Python 3
- FastAPI
- Pydantic
- Uvicorn
- JSON

---

## Project Structure

```
grocery-store-backend/
│
├── main.py
├── grocery.json
├── user.json
├── cart.json
├── order.json
├── routers/
│   ├── products.py
│   ├── users.py
│   └── orders.py
│
├── requirements.txt
└── README.md
```

---

## API Endpoints

### Products

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/products` | Get all products |
| GET | `/product/{product_id}` | Get product by ID |
| POST | `/product` | Add a new product |
| PUT | `/product/{product_id}` | Update product |
| DELETE | `/product/{product_id}` | Delete product |

---

### Users

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/users` | Get all users |
| POST | `/user` | Register a new user |

---

### Cart

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/cart/{cart_id}` | View cart |
| POST | `/cart` | Add item to cart |
| DELETE | `/cart/{product_id}` | Remove item from cart |

---

### Orders

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/order` | View all orders |
| GET | `/order/{user_id}` | View user's order |
| POST | `/order` | Place a new order |

---

## Installation

Clone the repository

```bash
git clone https://github.com/yourusername/grocery-store-backend.git
```

Navigate to the project folder

```bash
cd grocery-store-backend
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the server

```bash
uvicorn main:app --reload
```

---

## API Documentation

After running the server:

### Swagger UI

```
http://127.0.0.1:8000/docs
```

### ReDoc

```
http://127.0.0.1:8000/redoc
```

---

## What I Learned

- Building REST APIs with FastAPI
- CRUD Operations
- Request Validation using Pydantic
- Data Models
- Path Parameters
- Error Handling
- JSON File Handling
- Backend Project Structure
- API Documentation
- Multi-resource API Development

---

## Future Improvements

- MySQL / PostgreSQL Integration
- SQLAlchemy ORM
- JWT Authentication
- User Login System
- Search & Filtering
- Pagination
- Docker Support
- Unit Testing
- Role-Based Access Control (RBAC)
- Deployment on Render/Railway

---

## Screenshots

Add screenshots of:

- Swagger UI (`/docs`)
---

## Author

**Aditya**

Aspiring AI Engineer • Data Science Enthusiast • Backend Developer • Startup Builder

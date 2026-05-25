# python-ecommerce-api-with-sqlalchemy

A production-ready REST API built with **FastAPI**, **SQLAlchemy**, **Pydantic**, and **JWT** authentication. Uses **MySQL** as the database and **UUIDs** as primary keys.

---

## Tech Stack

| Tool | Purpose |
|---|---|
| FastAPI | Web framework |
| SQLAlchemy | ORM — talks to the database |
| Pydantic | Data validation |
| MySQL | Database |
| python-jose | JWT token creation and verification |
| passlib + bcrypt | Password hashing |
| pymysql | MySQL driver for SQLAlchemy |

---

## Features

- User registration and login with JWT authentication
- Protected routes — requires valid token
- Full product CRUD (create, read, update, delete)
- Order placement with automatic stock management
- Total price calculated automatically on the server
- UUID primary keys on all tables
- Passwords never stored in plain text

---

## Project Structure

```
├── main.py
├── requirements.txt
├── .env
└── app/
    ├── database.py        # MySQL connection + session
    ├── models.py          # User, Product, Order, OrderItem
    ├── schemas.py         # Pydantic request/response shapes
    ├── auth.py            # Password hashing + JWT
    └── routes/
        ├── auth.py        # /auth/register, /auth/login
        ├── products.py    # /products CRUD
        └── orders.py      # /orders place + view
```

---

## Database Schema

```
users ──< orders ──< order_items >── products
```

- A user can have many orders
- An order can have many order items
- Each order item links one product to one order

---

## Setup

**1. Clone the repo**
```bash
git clone https://github.com/rohn-negi/python-ecommerce-api-with-sqlalchemy.git
cd python-ecommerce-api-with-sqlalchemy
```

**2. Create a virtual environment**
```bash
python -m venv venv
venv\Scripts\activate       # Windows
source venv/bin/activate    # Mac/Linux
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Create a `.env` file in the root**
```
DATABASE_URL=mysql+pymysql://root:yourpassword@localhost:3306/ecommerce
SECRET_KEY=your-super-secret-key-change-this
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

**5. Create the database in MySQL**
```sql
CREATE DATABASE ecommerce;
```

**6. Run the server**
```bash
uvicorn main:app --reload
```

**7. Open the docs**
```
http://localhost:8000/docs
```

---

## API Endpoints

### Auth
| Method | Endpoint | Description | Protected |
|---|---|---|---|
| POST | /auth/register | Create a new account | No |
| POST | /auth/login | Login and get JWT token | No |

### Products
| Method | Endpoint | Description | Protected |
|---|---|---|---|
| POST | /products/ | Create a product | Yes |
| GET | /products/ | Get all products | Yes |
| GET | /products/{id} | Get one product | Yes |
| PUT | /products/{id} | Update a product | Yes |
| DELETE | /products/{id} | Delete a product | Yes |

### Orders
| Method | Endpoint | Description | Protected |
|---|---|---|---|
| POST | /orders/ | Place an order | Yes |
| GET | /orders/ | Get my orders | Yes |
| GET | /orders/{id} | Get one order | Yes |

---

## Usage Example

**Register**
```bash
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email": "alice@example.com", "username": "alice", "password": "secret123"}'
```

**Login**
```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "alice@example.com", "password": "secret123"}'
```

**Create a product**
```bash
curl -X POST http://localhost:8000/products/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name": "Headphones", "description": "Noise cancelling", "price": 79.99, "stock": 100}'
```

**Place an order**
```bash
curl -X POST http://localhost:8000/orders/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"items": [{"product_id": "YOUR_PRODUCT_UUID", "quantity": 2}]}'
```
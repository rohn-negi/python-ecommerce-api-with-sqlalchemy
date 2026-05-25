from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional, List



class UserCreate(BaseModel):
    email: EmailStr
    username: str = Field(min_length=3, max_length=50)
    password : str = Field(min_length=6)


    model_config = {
        "json_schema_extra" : {
            "example" : {
                "email" : "alice@example.com",
                "username" : "alice",
                "password" : "secret123"
            }
        }
    }


class UserResponse(BaseModel):
    id :str
    email : EmailStr
    username: str
    is_active: bool
    created_at: datetime

    model_config ={"from_attributes": True}





class UserLogin(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email:Optional[str] = None



class ProductCreate(BaseModel):
    name: str = Field(min_length=1, max_length=250)
    description: Optional[str] = None
    price: float = Field(gt=0)
    stock: int = Field(gt=0)

    model_config = {
        "json_schema_extra" : {
            "example": {
                "name": "Wireless Headphones",
                "description": "Noise cancelling headphones",
                "price": 79.99,
                "stock": 100
            }
        }
    }


class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = Field(default=None, gt=0)
    stock: Optional[int] = Field(default=None, gt=0)


class ProductResponse(BaseModel):
    id: str
    name: str
    description: Optional[str]
    price: float
    stock: int
    created_at: datetime


    model_config = {"from_attributes": True}


class OrderItemCreate(BaseModel):
    product_id: str
    quantity: int = Field(gt=0)


class OrderItemResponse(BaseModel):
    id: str
    product_id: str
    quantity: int
    unit_price: float

    product: ProductResponse

    model_config = {
        "from_attributes": True
    }


class OrderCreate(BaseModel):
    items: list[OrderItemCreate] = Field(min_length=1)

    model_config = {
        "json_schema_extra": {
            "example": {
                "items": [
                    {"product_id": "uuid-here", "quantity": 2},
                    {"product_id": "uuid-here", "quantity": 1}
                ]
            }
        }
    }


class OrderResponse(BaseModel):
    id: str
    user_id: str
    total_price: float
    status: str
    created_at: datetime
    
    items:list[OrderItemResponse]

    model_config = {
        "from_attributes" : True
    }
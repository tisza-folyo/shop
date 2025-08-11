from pydantic import BaseModel, Field, EmailStr, Field, field_validator
from typing import List


ShopName='Bolt'

class User(BaseModel):
    id: int
    name: str
    email: EmailStr
    
    @field_validator('id')
    def id_must_be_positive(cls, v):
        if v < 0:
            raise ValueError("ID must be non-negative")
        return v
    
class Basket(BaseModel):
    id: int
    user_id: int
    items: list
    
    @field_validator('id', 'user_id')
    def ids_must_be_positive(cls, v):
        if v < 0:
            raise ValueError("IDs must be non-negative")
        return v
    
class Item(BaseModel):
    item_id: int
    name: str
    brand: str
    price: float
    quantity: int
    
    @field_validator('item_id', 'quantity','price')
    def non_negative_ints(cls, v):
        if v < 0:
            raise ValueError("Integers must be non-negative")
        return v

    
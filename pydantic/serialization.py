from unittest.mock import Base

from pydantic import BaseModel , ConfigDict
from typing import List 
from datetime import datetime

class Address(BaseModel):
    street:str
    city:str
    zip_code:str
    
class User(BaseModel):
    id:int
    name:str
    email:str
    is_active:bool = True
    created_at:datetime
    address:Address
    tags:List[str] = []
    
    model_config = ConfigDict(
        json_encoders={datetime, lambda v: v.strftime('%d-%m-%y %H:%M:%S')}
    )
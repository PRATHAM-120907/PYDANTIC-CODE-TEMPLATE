from unittest.mock import Base
from datetime import datetime
from pydantic import BaseModel , field_validator, model_validator

class person(BaseModel):
    first_name:str
    last_name: str
    @field_validator("first_name", "last_name")
    
    def capital_letters(cls,v):
        if not v.istitle():
            raise ValueError("names must be captilized")
        return v
    
    
class User(BaseModel):
    email:str
    @field_validator('email')
    def normilized_email(cls,v):
        return v.lower().strip()
    
    
class product(BaseModel):
    price:str
    @field_validator("price",mode='before')
    def parse_price(cls,v):
        if isinstance(v, str):
            return float(v.replace('$' , ''))
        
        
        
class daterange(BaseModel):
    start_date:datetime
    end_date:datetime
    
    @model_validator(mode='after')
    def validate_date(cls,values):
        if values.start_date >= values.end_date:
            raise ValueError("end date must be start after the end date")
        return values
    
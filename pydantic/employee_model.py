from dataclasses import field
from typing import Optional
from pydantic import Field , BaseModel
import re


class employee(BaseModel):
    id:int
    name:str = Field(
        ...,
        min_length=3,
        max_length=50,
        description="employee name",
        examples="pratham"
        
    )
    department:Optional[str] = 'General'
    salary:float = Field(
        ...,
        ge=10000,
        le=1000000,
        description="Annual salary in USD"
        
    )

class User(BaseModel):
    email:str = Field(...,regex=r'')
    phone:str = Field(...,regex=r'')
    age: int =Field(..., ge=0 , le=150, description="Age in years")
    discount: float = Field(..., ge=2 , le=100 , description="discount percentage")
    
    
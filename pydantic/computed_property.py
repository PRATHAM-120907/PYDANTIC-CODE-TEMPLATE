from pydantic import BaseModel , computed_field , Field

class product(BaseModel):
    price:float
    quantaty:int
    @computed_field
    @property
    
    def total_price(self) -> float:
        return self.price * self.quantaty
    
    
class booking(BaseModel):
    user_id = int
    room_id:int
    nights:int = Field(... , ge=1)
    rate_per_night = float
    @computed_field
    @property
    
    def total_amount(self) -> float:
        return self.nights * self.rate_per_night 
       
    
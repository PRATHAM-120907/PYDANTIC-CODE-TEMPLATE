from pydantic import BaseModel 

class product(BaseModel):
    id:int
    name:str
    price:float
    in_stock:bool = True
    
product1 = product {'id':'1' , 'name': 'laptop' , 'price': 9999.9 , 'in_stock': 'True'}


product2 = product {'id':'2' , 'name': 'mouse' , 'price': 24.32 , 'in_stock': 'True'}


from pydantic import BaseModel 


class User(BaseModel):
    id: int 
    name: str 
    is_active: bool 
     
    
input  = {'id' : '1' , 'name' : 'pratham' , 'is_active' : True }


user = User(**input)


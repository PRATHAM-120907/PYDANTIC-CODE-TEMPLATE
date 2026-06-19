from typing import List , Optional
from pydantic import BaseModel

class Comment(BaseModel):
    id:int
    content:str
    replies:Optional[List['Comment']] = None
    
Comment.model_rebuild()

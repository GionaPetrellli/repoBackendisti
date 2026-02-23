from bson import ObjectId
from dataclasses import dataclass, field

    
@dataclass
class Book:
    title: str
    genre: str
    author: str
    isbn: str
    quotes: list[str] = field(default_factory=list)
    _id: ObjectId = field(default_factory = ObjectId) 

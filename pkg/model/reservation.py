from bson import ObjectId
from datetime import datetime
from dataclasses import dataclass, field


    
@dataclass
class Reservation:
    book_id: str  
    user_id: str  
    start_reservation: datetime
    end_reservation: datetime
    _id: ObjectId = field(default_factory=ObjectId)
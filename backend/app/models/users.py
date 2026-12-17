from sqlalchemy.orm import Mapped,mapped_column
from sqlalchemy import DateTime,String,func
from app.db.base import Base
import uuid
from datetime import datetime

class User(Base):
    __tablename__="users"
    id: Mapped[uuid.UUID]=mapped_column(primary_key=True,default=uuid.uuid1)
    email: Mapped[str]=mapped_column(String(255),unique=True,index=True)
    hashed_password: Mapped[str]=mapped_column(String(255))
    full_name:Mapped[str]=mapped_column(String(100))
    created_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),server_default=func.now())
    
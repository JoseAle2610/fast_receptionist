from typing import List
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Boolean, String

from fastapi_users.db import SQLAlchemyBaseUserTableUUID
from app.utils.base_model import Base, TimestampMixin

class User(SQLAlchemyBaseUserTableUUID, Base, TimestampMixin):
    __tablename__ = "users"



    
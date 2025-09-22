from pydantic import BaseModel
from datetime import date

class UserCreate(BaseModel):
    email: str
    password: str

class UserLogin(BaseModel):
    email: str
    password: str

class ApplicationCreate(BaseModel):
    company: str
    role: str
    status: str = "Applied"
    date_applied: date
    notes: str | None = None

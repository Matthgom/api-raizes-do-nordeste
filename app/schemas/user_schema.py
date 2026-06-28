from datetime import datetime
from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    nome: str
    email: EmailStr
    senha: str
    perfil: str = "operador"


class UserResponse(BaseModel):
    id: int
    nome: str
    email: EmailStr
    perfil: str
    ativo: bool
    criado_em: datetime

    model_config = {
        "from_attributes": True
    }
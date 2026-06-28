from pydantic import BaseModel


class UnidadeCreate(BaseModel):
    nome: str
    cidade: str
    estado: str
    canal: str


class UnidadeUpdate(BaseModel):
    nome: str | None = None
    cidade: str | None = None
    estado: str | None = None
    canal: str | None = None
    ativo: bool | None = None


class UnidadeResponse(BaseModel):
    id: int
    nome: str
    cidade: str
    estado: str
    canal: str
    ativo: bool

    model_config = {
        "from_attributes": True
    }
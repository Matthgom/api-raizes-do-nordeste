from pydantic import BaseModel, Field


class ProdutoCreate(BaseModel):
    nome: str
    descricao: str | None = None
    categoria: str | None = None
    preco: float = Field(gt=0)


class ProdutoUpdate(BaseModel):
    nome: str | None = None
    descricao: str | None = None
    categoria: str | None = None
    preco: float | None = Field(default=None, gt=0)
    ativo: bool | None = None


class ProdutoResponse(BaseModel):
    id: int
    nome: str
    descricao: str | None
    categoria: str | None
    preco: float
    ativo: bool

    model_config = {
        "from_attributes": True
    }
from pydantic import BaseModel, Field


class EstoqueCreate(BaseModel):
    produto_id: int
    unidade_id: int
    quantidade: int = Field(ge=0)


class EstoqueUpdate(BaseModel):
    quantidade: int = Field(ge=0)


class EstoqueResponse(BaseModel):
    id: int
    produto_id: int
    unidade_id: int
    quantidade: int

    model_config = {
        "from_attributes": True
    }
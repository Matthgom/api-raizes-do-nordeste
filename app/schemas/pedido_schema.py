from datetime import datetime

from pydantic import BaseModel, Field


class ItemPedidoCreate(BaseModel):
    produto_id: int
    quantidade: int = Field(gt=0)


class PedidoCreate(BaseModel):
    unidade_id: int
    cliente_nome: str
    canal: str
    itens: list[ItemPedidoCreate]


class ItemPedidoResponse(BaseModel):
    id: int
    produto_id: int
    quantidade: int
    preco_unitario: float
    subtotal: float

    model_config = {
        "from_attributes": True
    }


class PedidoResponse(BaseModel):
    id: int
    usuario_id: int
    unidade_id: int
    cliente_nome: str
    canal: str
    status: str
    valor_total: float
    criado_em: datetime
    itens: list[ItemPedidoResponse]

    model_config = {
        "from_attributes": True
    }
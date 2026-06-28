from datetime import datetime

from pydantic import BaseModel


class PagamentoMockCreate(BaseModel):
    pedido_id: int
    metodo: str
    aprovado: bool


class PagamentoResponse(BaseModel):
    id: int
    pedido_id: int
    metodo: str
    status: str
    valor: float
    criado_em: datetime

    model_config = {
        "from_attributes": True
    }
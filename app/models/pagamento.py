from datetime import datetime

from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.database import Base


class Pagamento(Base):
    __tablename__ = "pagamentos"

    id = Column(Integer, primary_key=True, index=True)
    pedido_id = Column(Integer, ForeignKey("pedidos.id"), unique=True, nullable=False)
    metodo = Column(String, nullable=False)
    status = Column(String, nullable=False)
    valor = Column(Float, nullable=False)
    criado_em = Column(DateTime, default=datetime.utcnow)

    pedido = relationship("Pedido")
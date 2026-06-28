from sqlalchemy import Boolean, Column, Integer, String

from app.database import Base


class Unidade(Base):
    __tablename__ = "unidades"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    cidade = Column(String, nullable=False)
    estado = Column(String, nullable=False)
    canal = Column(String, nullable=False)
    ativo = Column(Boolean, default=True)
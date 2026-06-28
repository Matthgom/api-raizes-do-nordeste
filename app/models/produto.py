from sqlalchemy import Boolean, Column, Float, Integer, String, Text

from app.database import Base


class Produto(Base):
    __tablename__ = "produtos"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    descricao = Column(Text, nullable=True)
    categoria = Column(String, nullable=True)
    preco = Column(Float, nullable=False)
    ativo = Column(Boolean, default=True)
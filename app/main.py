from fastapi import FastAPI

from app.database import Base, engine
from app.models import Estoque, ItemPedido, Pagamento, Pedido, Produto, Unidade, User
from app.routes import (
    auth_routes,
    estoque_routes,
    pagamento_routes,
    pedido_routes,
    produto_routes,
    unidade_routes,
    user_routes
)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API Raízes do Nordeste",
    description="API back-end para gestão de produtos, estoque, pedidos e pagamento mock.",
    version="1.0.0"
)

app.include_router(user_routes.router)
app.include_router(auth_routes.router)
app.include_router(unidade_routes.router)
app.include_router(produto_routes.router)
app.include_router(estoque_routes.router)
app.include_router(pedido_routes.router)
app.include_router(pagamento_routes.router)


@app.get("/")
def home():
    return {
        "mensagem": "API Raízes do Nordeste está funcionando!"
    }
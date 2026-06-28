from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.auth.dependencies import obter_usuario_atual
from app.database import get_db
from app.models.pedido import Pedido
from app.models.user import User
from app.schemas.pedido_schema import PedidoCreate, PedidoResponse
from app.services.pedido_service import criar_pedido_service

router = APIRouter(
    prefix="/pedidos",
    tags=["Pedidos"]
)


@router.post("/", response_model=PedidoResponse, status_code=status.HTTP_201_CREATED)
def criar_pedido(
    pedido: PedidoCreate,
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    return criar_pedido_service(
        dados_pedido=pedido,
        usuario_atual=usuario_atual,
        db=db
    )


@router.get("/", response_model=list[PedidoResponse])
def listar_pedidos(
    canal: str | None = None,
    status_pedido: str | None = None,
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    query = db.query(Pedido)

    if canal is not None:
        query = query.filter(Pedido.canal == canal)

    if status_pedido is not None:
        query = query.filter(Pedido.status == status_pedido)

    return query.all()


@router.get("/{pedido_id}", response_model=PedidoResponse)
def buscar_pedido(
    pedido_id: int,
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    pedido = db.query(Pedido).filter(Pedido.id == pedido_id).first()

    if not pedido:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pedido não encontrado."
        )

    return pedido
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.auth.dependencies import obter_usuario_atual
from app.database import get_db
from app.models.pagamento import Pagamento
from app.models.user import User
from app.schemas.pagamento_schema import PagamentoMockCreate, PagamentoResponse
from app.services.pagamento_service import processar_pagamento_mock_service

router = APIRouter(
    prefix="/pagamentos",
    tags=["Pagamentos"]
)


@router.post("/mock", response_model=PagamentoResponse, status_code=status.HTTP_201_CREATED)
def processar_pagamento_mock(
    pagamento: PagamentoMockCreate,
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    return processar_pagamento_mock_service(
        dados_pagamento=pagamento,
        db=db
    )


@router.get("/", response_model=list[PagamentoResponse])
def listar_pagamentos(
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    return db.query(Pagamento).all()


@router.get("/{pagamento_id}", response_model=PagamentoResponse)
def buscar_pagamento(
    pagamento_id: int,
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    pagamento = db.query(Pagamento).filter(Pagamento.id == pagamento_id).first()

    if not pagamento:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pagamento não encontrado."
        )

    return pagamento
from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.pagamento import Pagamento
from app.models.pedido import Pedido
from app.schemas.pagamento_schema import PagamentoMockCreate


def processar_pagamento_mock_service(
    dados_pagamento: PagamentoMockCreate,
    db: Session
):
    pedido = db.query(Pedido).filter(Pedido.id == dados_pagamento.pedido_id).first()

    if not pedido:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pedido não encontrado."
        )

    pagamento_existente = db.query(Pagamento).filter(
        Pagamento.pedido_id == dados_pagamento.pedido_id
    ).first()

    if pagamento_existente:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Este pedido já possui pagamento registrado."
        )

    if pedido.status == "pago":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Pedido já está pago."
        )

    if pedido.status == "cancelado":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Pedido cancelado não pode receber pagamento."
        )

    status_pagamento = "aprovado" if dados_pagamento.aprovado else "recusado"

    novo_pagamento = Pagamento(
        pedido_id=pedido.id,
        metodo=dados_pagamento.metodo,
        status=status_pagamento,
        valor=pedido.valor_total
    )

    if dados_pagamento.aprovado:
        pedido.status = "pago"
    else:
        pedido.status = "pagamento_recusado"

    db.add(novo_pagamento)
    db.commit()
    db.refresh(novo_pagamento)

    return novo_pagamento
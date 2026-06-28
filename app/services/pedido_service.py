from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.estoque import Estoque
from app.models.pedido import ItemPedido, Pedido
from app.models.produto import Produto
from app.models.unidade import Unidade
from app.models.user import User
from app.schemas.pedido_schema import PedidoCreate


def criar_pedido_service(
    dados_pedido: PedidoCreate,
    usuario_atual: User,
    db: Session
):
    if not dados_pedido.itens:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="O pedido deve possuir ao menos um item."
        )

    unidade = db.query(Unidade).filter(Unidade.id == dados_pedido.unidade_id).first()

    if not unidade:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Unidade não encontrada."
        )

    if not unidade.ativo:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Unidade inativa."
        )

    valor_total = 0
    itens_processados = []

    for item in dados_pedido.itens:
        produto = db.query(Produto).filter(Produto.id == item.produto_id).first()

        if not produto:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Produto ID {item.produto_id} não encontrado."
            )

        if not produto.ativo:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Produto ID {item.produto_id} está inativo."
            )

        estoque = db.query(Estoque).filter(
            Estoque.produto_id == item.produto_id,
            Estoque.unidade_id == dados_pedido.unidade_id
        ).first()

        if not estoque:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Não existe estoque para o produto ID {item.produto_id} nesta unidade."
            )

        if estoque.quantidade < item.quantidade:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Estoque insuficiente para o produto ID {item.produto_id}."
            )

        subtotal = produto.preco * item.quantidade
        valor_total += subtotal

        itens_processados.append({
            "produto": produto,
            "estoque": estoque,
            "quantidade": item.quantidade,
            "preco_unitario": produto.preco,
            "subtotal": subtotal
        })

    novo_pedido = Pedido(
        usuario_id=usuario_atual.id,
        unidade_id=dados_pedido.unidade_id,
        cliente_nome=dados_pedido.cliente_nome,
        canal=dados_pedido.canal,
        status="pendente_pagamento",
        valor_total=valor_total
    )

    db.add(novo_pedido)
    db.commit()
    db.refresh(novo_pedido)

    for item in itens_processados:
        novo_item = ItemPedido(
            pedido_id=novo_pedido.id,
            produto_id=item["produto"].id,
            quantidade=item["quantidade"],
            preco_unitario=item["preco_unitario"],
            subtotal=item["subtotal"]
        )

        item["estoque"].quantidade -= item["quantidade"]

        db.add(novo_item)

    db.commit()
    db.refresh(novo_pedido)

    return novo_pedido
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.auth.dependencies import obter_usuario_atual
from app.database import get_db
from app.models.estoque import Estoque
from app.models.produto import Produto
from app.models.unidade import Unidade
from app.models.user import User
from app.schemas.estoque_schema import EstoqueCreate, EstoqueResponse, EstoqueUpdate

router = APIRouter(
    prefix="/estoques",
    tags=["Estoques"]
)


@router.post("/", response_model=EstoqueResponse, status_code=status.HTTP_201_CREATED)
def criar_estoque(
    estoque: EstoqueCreate,
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    produto = db.query(Produto).filter(Produto.id == estoque.produto_id).first()

    if not produto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Produto não encontrado."
        )

    if not produto.ativo:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Produto inativo."
        )

    unidade = db.query(Unidade).filter(Unidade.id == estoque.unidade_id).first()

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

    estoque_existente = db.query(Estoque).filter(
        Estoque.produto_id == estoque.produto_id,
        Estoque.unidade_id == estoque.unidade_id
    ).first()

    if estoque_existente:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Já existe estoque cadastrado para este produto nesta unidade."
        )

    novo_estoque = Estoque(
        produto_id=estoque.produto_id,
        unidade_id=estoque.unidade_id,
        quantidade=estoque.quantidade
    )

    db.add(novo_estoque)
    db.commit()
    db.refresh(novo_estoque)

    return novo_estoque


@router.get("/", response_model=list[EstoqueResponse])
def listar_estoques(
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    return db.query(Estoque).all()


@router.get("/{estoque_id}", response_model=EstoqueResponse)
def buscar_estoque(
    estoque_id: int,
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    estoque = db.query(Estoque).filter(Estoque.id == estoque_id).first()

    if not estoque:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Estoque não encontrado."
        )

    return estoque


@router.put("/{estoque_id}", response_model=EstoqueResponse)
def atualizar_estoque(
    estoque_id: int,
    dados_estoque: EstoqueUpdate,
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    estoque = db.query(Estoque).filter(Estoque.id == estoque_id).first()

    if not estoque:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Estoque não encontrado."
        )

    estoque.quantidade = dados_estoque.quantidade

    db.commit()
    db.refresh(estoque)

    return estoque
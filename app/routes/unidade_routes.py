from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.auth.dependencies import obter_usuario_atual
from app.database import get_db
from app.models.unidade import Unidade
from app.models.user import User
from app.schemas.unidade_schema import UnidadeCreate, UnidadeResponse, UnidadeUpdate

router = APIRouter(
    prefix="/unidades",
    tags=["Unidades"]
)


@router.post("/", response_model=UnidadeResponse, status_code=status.HTTP_201_CREATED)
def criar_unidade(
    unidade: UnidadeCreate,
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    nova_unidade = Unidade(
        nome=unidade.nome,
        cidade=unidade.cidade,
        estado=unidade.estado,
        canal=unidade.canal,
        ativo=True
    )

    db.add(nova_unidade)
    db.commit()
    db.refresh(nova_unidade)

    return nova_unidade


@router.get("/", response_model=list[UnidadeResponse])
def listar_unidades(
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    return db.query(Unidade).all()


@router.get("/{unidade_id}", response_model=UnidadeResponse)
def buscar_unidade(
    unidade_id: int,
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    unidade = db.query(Unidade).filter(Unidade.id == unidade_id).first()

    if not unidade:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Unidade não encontrada."
        )

    return unidade


@router.put("/{unidade_id}", response_model=UnidadeResponse)
def atualizar_unidade(
    unidade_id: int,
    dados_unidade: UnidadeUpdate,
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    unidade = db.query(Unidade).filter(Unidade.id == unidade_id).first()

    if not unidade:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Unidade não encontrada."
        )

    if dados_unidade.nome is not None:
        unidade.nome = dados_unidade.nome

    if dados_unidade.cidade is not None:
        unidade.cidade = dados_unidade.cidade

    if dados_unidade.estado is not None:
        unidade.estado = dados_unidade.estado

    if dados_unidade.canal is not None:
        unidade.canal = dados_unidade.canal

    if dados_unidade.ativo is not None:
        unidade.ativo = dados_unidade.ativo

    db.commit()
    db.refresh(unidade)

    return unidade
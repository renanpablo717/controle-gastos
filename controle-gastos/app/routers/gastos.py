from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import schemas, crud
from ..database import get_db

router = APIRouter(prefix="/gastos", tags=["Gastos"])

@router.post("/", response_model=schemas.GastoResponse)
def criar(gasto: schemas.GastoCreate, db: Session = Depends(get_db)):
    return crud.criar_gasto(db, gasto)

@router.get("/", response_model=list[schemas.GastoResponse])
def listar(categoria: str | None = None, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.listar_gastos(db, categoria, skip, limit)

@router.get("/{gasto_id}", response_model=schemas.GastoResponse)
def buscar(gasto_id: int, db: Session = Depends(get_db)):
    gasto = crud.buscar_gasto(db, gasto_id)
    if not gasto:
        raise HTTPException(status_code=404, detail="Gasto não encontrado")
    return gasto

@router.put("/{gasto_id}", response_model=schemas.GastoResponse)
def atualizar(gasto_id: int, dados: schemas.GastoCreate, db: Session = Depends(get_db)):
    gasto = crud.atualizar_gasto(db, gasto_id, dados)
    if not gasto:
        raise HTTPException(status_code=404, detail="Gasto não encontrado")
    return gasto

@router.delete("/{gasto_id}")
def deletar(gasto_id: int, db: Session = Depends(get_db)):
    gasto = crud.deletar_gasto(db, gasto_id)
    if not gasto:
        raise HTTPException(status_code=404, detail="Gasto não encontrado")
    return {"mensagem": "Gasto deletado com sucesso"}
from sqlalchemy.orm import Session
from . import models, schemas

def criar_gasto(db: Session, gasto: schemas.GastoCreate):
    db_gasto = models.Gasto(**gasto.dict())
    db.add(db_gasto)
    db.commit()
    db.refresh(db_gasto)
    return db_gasto

def listar_gastos(db: Session, categoria: str | None = None, skip: int = 0, limit: int = 100):
    query = db.query(models.Gasto)
    if categoria:
        query = query.filter(models.Gasto.categoria == categoria)
    return query.offset(skip).limit(limit).all()

def buscar_gasto(db: Session, gasto_id: int):
    return db.query(models.Gasto).filter(models.Gasto.id == gasto_id).first()

def atualizar_gasto(db: Session, gasto_id: int, dados: schemas.GastoCreate):
    gasto = buscar_gasto(db, gasto_id)
    if gasto:
        for campo, valor in dados.dict().items():
            setattr(gasto, campo, valor)
        db.commit()
        db.refresh(gasto)
    return gasto

def deletar_gasto(db: Session, gasto_id: int):
    gasto = buscar_gasto(db, gasto_id)
    if gasto:
        db.delete(gasto)
        db.commit()
    return gasto
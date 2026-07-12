from pydantic import BaseModel
from datetime import date

class GastoBase(BaseModel):
    descricao: str
    valor: float
    categoria: str
    data: date

class GastoCreate(GastoBase):
    pass

class GastoResponse(GastoBase):
    id: int

    class Config:
        from_attributes = True  # (orm_mode em versões antigas do pydantic)
from pydantic import BaseModel
from datetime import date
from typing import Optional

class UsuarioCreate(BaseModel):
    nome: str
    email: str
    senha: str
    tipo: str = "consultor"

class UsuarioOut(BaseModel):
    id: int
    nome: str
    email: str
    tipo: str
    class Config:
        from_attributes = True

class EmpresaCreate(BaseModel):
    nome: str
    cnpj: Optional[str] = None
    cidade: Optional[str] = None

class EmpresaOut(EmpresaCreate):
    id: int
    class Config:
        from_attributes = True

class DocumentoCreate(BaseModel):
    nome: str
    data_vencimento: Optional[date] = None
    status: str = "pendente"

class DocumentoOut(DocumentoCreate):
    id: int
    empresa_id: int
    class Config:
        from_attributes = True

class ItemChecklistCreate(BaseModel):
    descricao: str

class ItemChecklistOut(BaseModel):
    id: int
    descricao: str
    concluido: bool
    empresa_id: int
    class Config:
        from_attributes = True

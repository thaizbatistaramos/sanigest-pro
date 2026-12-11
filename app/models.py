from sqlalchemy import Column, Integer, String, Boolean, Date, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class Usuario(Base):
    __tablename__ = "usuarios"
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    senha_hash = Column(String, nullable=False)
    tipo = Column(String, default="consultor")  # consultor | empresa
    empresas = relationship("Empresa", back_populates="consultor")

class Empresa(Base):
    __tablename__ = "empresas"
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    cnpj = Column(String, unique=True, index=True)
    cidade = Column(String)
    consultor_id = Column(Integer, ForeignKey("usuarios.id"))
    consultor = relationship("Usuario", back_populates="empresas")
    documentos = relationship("Documento", back_populates="empresa")
    checklist = relationship("ItemChecklist", back_populates="empresa")

class Documento(Base):
    __tablename__ = "documentos"
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)  # ex.: Alvará Sanitário, Licença de Funcionamento
    data_vencimento = Column(Date)
    status = Column(String, default="pendente")  # pendente | em_dia | vencido
    empresa_id = Column(Integer, ForeignKey("empresas.id"))
    empresa = relationship("Empresa", back_populates="documentos")
    criado_em = Column(DateTime, default=datetime.utcnow)

class ItemChecklist(Base):
    __tablename__ = "checklist"
    id = Column(Integer, primary_key=True, index=True)
    descricao = Column(String, nullable=False)
    concluido = Column(Boolean, default=False)
    empresa_id = Column(Integer, ForeignKey("empresas.id"))
    empresa = relationship("Empresa", back_populates="checklist")

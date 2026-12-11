from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import FileResponse
from pathlib import Path
from sqlalchemy.orm import Session
from .database import Base, engine, get_db
from . import models, schemas, auth

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="SaniGest Pro",
    description="Gestão inteligente de documentos e conformidade sanitária",
    version="0.1.0",
)

@app.get("/")
def raiz():
    return FileResponse(Path(__file__).parent / "static" / "index.html")

# --- Usuários / autenticação ---
@app.post("/usuarios", response_model=schemas.UsuarioOut)
def criar_usuario(dados: schemas.UsuarioCreate, db: Session = Depends(get_db)):
    if db.query(models.Usuario).filter(models.Usuario.email == dados.email).first():
        raise HTTPException(status_code=400, detail="E-mail já cadastrado")
    usuario = models.Usuario(
        nome=dados.nome, email=dados.email,
        senha_hash=auth.hash_senha(dados.senha), tipo=dados.tipo,
    )
    db.add(usuario); db.commit(); db.refresh(usuario)
    return usuario

@app.post("/login")
def login(email: str, senha: str, db: Session = Depends(get_db)):
    usuario = db.query(models.Usuario).filter(models.Usuario.email == email).first()
    if not usuario or not auth.verificar_senha(senha, usuario.senha_hash):
        raise HTTPException(status_code=401, detail="E-mail ou senha inválidos")
    return {"access_token": auth.criar_token(usuario.id), "token_type": "bearer"}

# --- Empresas ---
@app.post("/empresas", response_model=schemas.EmpresaOut)
def criar_empresa(dados: schemas.EmpresaCreate, db: Session = Depends(get_db)):
    empresa = models.Empresa(**dados.model_dump())
    db.add(empresa); db.commit(); db.refresh(empresa)
    return empresa

@app.get("/empresas", response_model=list[schemas.EmpresaOut])
def listar_empresas(db: Session = Depends(get_db)):
    return db.query(models.Empresa).all()

# --- Documentos e prazos ---
@app.post("/empresas/{empresa_id}/documentos", response_model=schemas.DocumentoOut)
def criar_documento(empresa_id: int, dados: schemas.DocumentoCreate, db: Session = Depends(get_db)):
    doc = models.Documento(empresa_id=empresa_id, **dados.model_dump())
    db.add(doc); db.commit(); db.refresh(doc)
    return doc

@app.get("/empresas/{empresa_id}/documentos", response_model=list[schemas.DocumentoOut])
def listar_documentos(empresa_id: int, db: Session = Depends(get_db)):
    return db.query(models.Documento).filter(models.Documento.empresa_id == empresa_id).all()

@app.get("/documentos/vencendo")
def documentos_vencendo(db: Session = Depends(get_db)):
    """Documentos com vencimento próximo ou já vencidos (alerta anti-vencimento)."""
    from datetime import date, timedelta
    limite = date.today() + timedelta(days=30)
    docs = db.query(models.Documento).filter(
        models.Documento.data_vencimento != None,
        models.Documento.data_vencimento <= limite,
    ).all()
    return [{"id": d.id, "nome": d.nome, "vencimento": str(d.data_vencimento),
             "empresa_id": d.empresa_id} for d in docs]

# --- Checklist ---
@app.post("/empresas/{empresa_id}/checklist", response_model=schemas.ItemChecklistOut)
def criar_item(empresa_id: int, dados: schemas.ItemChecklistCreate, db: Session = Depends(get_db)):
    item = models.ItemChecklist(empresa_id=empresa_id, descricao=dados.descricao)
    db.add(item); db.commit(); db.refresh(item)
    return item

@app.patch("/checklist/{item_id}/concluir", response_model=schemas.ItemChecklistOut)
def concluir_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.ItemChecklist).get(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item não encontrado")
    item.concluido = True
    db.commit(); db.refresh(item)
    return item


@app.get("/empresas/{empresa_id}/checklist", response_model=list[schemas.ItemChecklistOut])
def listar_checklist(empresa_id: int, db: Session = Depends(get_db)):
    return db.query(models.ItemChecklist).filter(
        models.ItemChecklist.empresa_id == empresa_id).all()

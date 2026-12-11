# SaniGest Pro

Plataforma de gestão sanitária que conecta consultores de Vigilância
Sanitária às empresas que eles atendem, para acompanhar documentos,
prazos, pendências e checklists em um só lugar — evitando documentos
vencidos e falhas de organização.

## Funcionalidades (em desenvolvimento)

- Cadastro de usuários (consultores e empresas) com autenticação JWT
- Cadastro de empresas atendidas
- Controle de documentos com data de vencimento
- Alerta de documentos vencendo nos próximos 30 dias
- Checklist de conformidade por empresa

## Tecnologias

- React + JavaScript/JSX + HTML/CSS (front-end, em desenvolvimento)
- Python + FastAPI (backend/API)
- PostgreSQL (banco de dados; SQLite para desenvolvimento local)
- SQLAlchemy (ORM)

## Como rodar localmente

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Abra a tela do sistema em http://127.0.0.1:8000
(a documentação interativa da API fica em http://127.0.0.1:8000/docs)

Para usar PostgreSQL, defina a variável de ambiente:

```bash
DATABASE_URL=postgresql://usuario:senha@localhost:5432/sanigest
```

## Status

Projeto em desenvolvimento, criado para portfólio.

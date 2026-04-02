# 🚀 FastAPI Secure Boilerplate

Uma API simples usando **FastAPI** com boas práticas de segurança já
aplicadas.\
Ideal como ponto de partida para projetos reais 🔐

------------------------------------------------------------------------

## 📦 Tecnologias utilizadas

-   FastAPI
-   Uvicorn
-   Pydantic / Pydantic Settings
-   Passlib (bcrypt)
-   Python-JOSE (JWT)

------------------------------------------------------------------------

## 🔐 Recursos de segurança implementados

✅ Hash de senha com bcrypt\
✅ Autenticação com JWT (com expiração)\
✅ Proteção de rotas (OAuth2)\
✅ Validação de dados com Pydantic\
✅ CORS restrito\
✅ Headers de segurança\
✅ Uso de variáveis de ambiente (.env)

------------------------------------------------------------------------

## 📁 Estrutura do projeto

    app/
    │
    ├── main.py
    ├── core/
    │   ├── config.py
    │   └── security.py
    │
    ├── models/
    │   └── user.py
    │
    ├── routes/
    │   └── auth.py
    │
    ├── dependencies/
    │   └── auth.py
    │
    └── db/
        └── fake_db.py

------------------------------------------------------------------------

## ⚙️ Configuração do ambiente

### 1. Clone o projeto

    git clone <repo-url>
    cd <repo>

### 2. Crie o ambiente virtual

    python -m venv venv
    source venv/bin/activate
    venv\Scripts\activate

### 3. Instale as dependências

    pip install fastapi uvicorn python-jose passlib[bcrypt] pydantic-settings python-dotenv

------------------------------------------------------------------------

## 🔑 Variáveis de ambiente

Crie um arquivo `.env` na raiz:

    SECRET_KEY=super-secret-muito-seguro
    ALGORITHM=HS256
    ACCESS_TOKEN_EXPIRE_MINUTES=30

------------------------------------------------------------------------

## ▶️ Rodando o projeto

    uvicorn app.main:app --reload

Acesse: http://127.0.0.1:8000/docs

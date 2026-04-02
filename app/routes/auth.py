from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from app.models.user import UserCreate, Token
from app.core.security import hash_password, verify_password, create_access_token
from app.db.fake_db import fake_db

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register")
def register(user: UserCreate):
    if user.email in fake_db:
        raise HTTPException(status_code=400, detail="Usuário já existe")

    fake_db[user.email] = hash_password(user.password)
    return {"msg": "Usuário criado"}

@router.post("/login", response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user_password = fake_db.get(form_data.username)

    if not user_password or not verify_password(form_data.password, user_password):
        raise HTTPException(status_code=401, detail="Credenciais inválidas")

    token = create_access_token({"sub": form_data.username})
    return {"access_token": token, "token_type": "bearer"}
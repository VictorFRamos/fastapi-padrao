from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from app.routes import auth
from app.dependencies.auth import get_current_user

app = FastAPI()

# 🌐 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://meusite.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 🛡 Headers de segurança
@app.middleware("http")
async def security_headers(request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Content-Security-Policy"] = "default-src 'self'"
    return response

# 🔗 rotas
app.include_router(auth.router)

# 🔐 rota protegida
@app.get("/protected")
def protected(user: str = Depends(get_current_user)):
    return {"msg": f"Olá {user}, acesso autorizado 🔐"}
# ============================================================
# ROUTER: Autenticacion de Usuarios
# ============================================================
# Implementa un sistema de autenticacion usando
# OAuth2 con Bearer Token (flujo de contrasena)
# Autenticacion por EMAIL en lugar de username
# ============================================================

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel

router_auth = APIRouter(tags=["auth"])

oauth2 = OAuth2PasswordBearer(tokenUrl="login")

# ------------------------------------------------------------
# MODELOS DE DATOS
# ------------------------------------------------------------
class User(BaseModel):
    username: str
    full_name: str
    email: str
    disable: bool

class UserDB(User):
    password: str

# ------------------------------------------------------------
# BASE DE DATOS SIMULADA
# Clave primaria: EMAIL
# ------------------------------------------------------------
users_db = {
    "moises.mejia1614@gmail.com": {
        "username": "mocheche",
        "full_name": "moises mejia",
        "email": "moises.mejia1614@gmail.com",
        "disable": False,
        "password": "123456"
    },
    "esteban2006@gmail.com": {
        "username": "esteban16",
        "full_name": "esteban montoya",
        "email": "esteban2006@gmail.com",
        "disable": False,
        "password": "1234567"
    }
}

# ------------------------------------------------------------
# FUNCIONES AUXILIARES
# ------------------------------------------------------------
def search_user_db(user_key: str):
    if user_key in users_db:
        return UserDB(**users_db[user_key])
    return None

def search_user(user_key: str):
    if user_key in users_db:
        return User(**users_db[user_key])
    return None

# ------------------------------------------------------------
# POST /register
# Crea un nuevo usuario validando:
# 1. Email no repetido
# 2. Contrasena con longitud minima
# ------------------------------------------------------------
@router_auth.post("/register", status_code=201)
async def register(user: UserDB):
    if user.email in users_db:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El correo ya esta registrado"
        )

    if len(user.password) < 6:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="La contrasena debe tener al menos 6 caracteres"
        )

    users_db[user.email] = user.model_dump()
    return User(**users_db[user.email])

# ------------------------------------------------------------
# POST /login
# Inicio de sesion por EMAIL y contrasena
# ------------------------------------------------------------
@router_auth.post("/login")
async def login(form: OAuth2PasswordRequestForm = Depends()):
    user_data = users_db.get(form.username)

    if not user_data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El correo no esta registrado"
        )

    user = search_user_db(form.username)

    if not form.password == user.password:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="La contrasena no es correcta"
        )

    return {"access_token": user.email, "token_type": "bearer"}

# ------------------------------------------------------------
# DEPENDENCIA: current_user
# ------------------------------------------------------------
async def current_user(token: str = Depends(oauth2)):
    user = search_user(token)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales de autenticacion invalidas"
        )

    if user.disable:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El usuario no tiene plata pa pagar la suscripcion"
        )

    return user

# ------------------------------------------------------------
# GET /user/me
# Ruta protegida: retorna el usuario autenticado
# ------------------------------------------------------------
@router_auth.get("/user/me")
async def me(user: User = Depends(current_user)):
    return user

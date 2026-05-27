# ============================================================
# ROUTER: Autenticacion de Usuarios
# ============================================================
# Implementa un sistema de autenticacion usando
# OAuth2 con Bearer Token (flujo de contrasena)
# Autenticacion por EMAIL en lugar de username
#
# CONCEPTOS CLAVE:
# - OAuth2: Protocolo de autorización estándar
# - Bearer Token: Token que el cliente envía en el header
#   "Authorization: Bearer <token>" para acceder a rutas protegidas
# - Depends(): Sistema de inyección de dependencias de FastAPI
# ============================================================

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel

router_auth = APIRouter(tags=["auth"])

# OAuth2PasswordBearer: Esquema de seguridad que:
# 1. Espera un token en el header "Authorization: Bearer <token>"
# 2. tokenUrl="login" indica al frontend dónde obtener el token
# 3. Si no hay token, devuelve 401 automáticamente
oauth2 = OAuth2PasswordBearer(tokenUrl="login")

# ------------------------------------------------------------
# MODELOS DE DATOS (Pydantic)
# Pydantic: Biblioteca de validación de datos basada en type hints
# BaseModel: Clase base para definir esquemas de datos
# FastAPI usa estos modelos para:
#   - Validar datos de entrada automáticamente
#   - Generar documentación interactiva (Swagger/OpenAPI)
#   - Serializar/deserializar JSON
# ------------------------------------------------------------
class User(BaseModel):
    username: str
    full_name: str
    email: str
    disable: bool

# UserDB hereda de User (herencia de modelos Pydantic)
# Añade el campo password que NO debe exponerse al cliente
class UserDB(User):
    password: str

# ------------------------------------------------------------
# BASE DE DATOS SIMULADA
# Clave primaria: EMAIL
# En un entorno real, esto sería una base de datos real
# (PostgreSQL, MySQL, MongoDB, etc.) con contraseñas hasheadas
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
# search_user_db: Retorna el usuario con contraseña (UserDB)
# search_user: Retorna el usuario sin contraseña (User)
# El operador ** (unpacking) expande el diccionario como kwargs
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
# 1. Email no repetido (clave única)
# 2. Contrasena con longitud minima (securidad básica)
#
# status_code=201: Código HTTP "Created" (recurso creado exitosamente)
# HTTPException: Lanza errores HTTP con código y mensaje personalizado
# ------------------------------------------------------------
@router_auth.post("/register", status_code=201)
async def register(user: UserDB):
    # Validación: email único
    if user.email in users_db:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El correo ya esta registrado"
        )

    # Validación: longitud mínima de contraseña
    if len(user.password) < 6:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="La contrasena debe tener al menos 6 caracteres"
        )

    # model_dump() convierte el modelo Pydantic a diccionario
    users_db[user.email] = user.model_dump()
    return User(**users_db[user.email])

# ------------------------------------------------------------
# POST /login
# Inicio de sesion por EMAIL y contrasena
# OAuth2PasswordRequestForm: Clase que espera los campos:
#   - username (usamos email aquí)
#   - password
# Depends(): Inyección de dependencia - FastAPI extrae automáticamente
#   los datos del formulario y los valida
# ------------------------------------------------------------
@router_auth.post("/login")
async def login(form: OAuth2PasswordRequestForm = Depends()):
    # Buscar usuario por email (en el campo "username" del formulario)
    user_data = users_db.get(form.username)

    if not user_data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El correo no esta registrado"
        )

    user = search_user_db(form.username)

    # Validar contraseña
    if not form.password == user.password:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="La contrasena no es correcta"
        )

    # Retorna el token (usamos el email como token simplificado)
    # En producción se usaría JWT (JSON Web Token) firmado
    return {"access_token": user.email, "token_type": "bearer"}

# ------------------------------------------------------------
# DEPENDENCIA: current_user
# Las dependencias en FastAPI son funciones que se ejecutan
# antes que el endpoint. Sirven para:
#   - Validar autenticación
#   - Obtener datos de la base de datos
#   - Verificar permisos
# Se inyectan con: user: User = Depends(current_user)
# ------------------------------------------------------------
async def current_user(token: str = Depends(oauth2)):
    # oauth2 extrae el token del header Authorization automáticamente
    user = search_user(token)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales de autenticacion invalidas"
        )

    # Verificar si el usuario está deshabilitado
    if user.disable:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El usuario no tiene plata pa pagar la suscripcion"
        )

    return user

# ------------------------------------------------------------
# GET /user/me
# Ruta protegida: retorna el usuario autenticado
# Usa Depends(current_user) para inyectar el usuario autenticado
# Si el token es inválido, devuelve 401 automáticamente
# ------------------------------------------------------------
@router_auth.get("/user/me")
async def me(user: User = Depends(current_user)):
    return user

# ============================================================
# ROUTER: Autenticación de Usuarios
# ============================================================
# Implementa un sistema de autenticación básico usando
# OAuth2 con Bearer Token (flujo de contraseña)
# ============================================================

from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel

# Creamos una instancia de FastAPI para este submódulo de autenticación
app: FastAPI = FastAPI()

# OAuth2PasswordBearer define la estrategia de autenticación:
# - OAuth2: estándar de autorización
# - Bearer: el cliente envía un token en el header "Authorization"
# - tokenUrl: endpoint donde se obtendrá el token ("/login")
oauth2: OAuth2PasswordBearer = OAuth2PasswordBearer(tokenUrl="login")

# ------------------------------------------------------------
# MODELOS DE DATOS
# ------------------------------------------------------------
# User: representa la información pública del usuario
class User(BaseModel):
    username: str
    full_name: str
    email: str
    disable: bool

# UserDB: hereda de User y agrega la contraseña (solo para uso interno)
class UserDB(User):
    password: str

# ------------------------------------------------------------
# BASE DE DATOS SIMULADA
# Diccionario que almacena usuarios con sus credenciales
# ------------------------------------------------------------
users_db = {
    "Moises": {
        "username": "mocheche",
        "full_name": "moises mejia",
        "email": "moises.mejia1614@gmail.com",
        "disable": False,
        "password": "123456"
    },
    "Esteban": {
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
# Busca un usuario en la base de datos por su clave (username)
# y retorna un objeto UserDB con todos los datos (incluyendo password)
def search_user_db(user_key: str):
    if user_key in users_db:
        return UserDB(**users_db[user_key])
    return None

# Busca un usuario y retorna solo los datos públicos (sin password)
def search_user(user_key: str):
    if user_key in users_db:
        return User(**users_db[user_key])
    return None

# ------------------------------------------------------------
# POST /login
# Endpoint de inicio de sesión:
# 1. Recibe username y password en formato de formulario OAuth2
# 2. Verifica que el usuario exista
# 3. Verifica que la contraseña sea correcta
# 4. Retorna un token de acceso (en este ejemplo es el username)
# ------------------------------------------------------------
@app.post("/login")
async def login(form: OAuth2PasswordRequestForm = Depends()):
    user_data = users_db.get(form.username)

    if not user_data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El usuario no es correcto"
        )

    user = search_user_db(form.username)

    if not form.password == user.password:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="La contraseña no es correcta"
        )

    return {"access_token": user.username, "token_type": "bearer"}

# ------------------------------------------------------------
# FUNCION DE DEPENDENCIA: current_user
# Se ejecuta automáticamente en las rutas protegidas
# 1. Extrae el token del header Authorization
# 2. Busca el usuario correspondiente
# 3. Verifica que la cuenta no esté deshabilitada
# 4. Retorna el usuario autenticado
# ------------------------------------------------------------
async def current_user(token: str = Depends(oauth2)):
    user = search_user(token)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales de autenticación inválidas"
        )

    if user.disable:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El usuario no tiene plata pa pagar la suscripción"
        )

    return user

# ------------------------------------------------------------
# GET /user/me
# Ruta protegida: requiere autenticación
# Retorna los datos del usuario autenticado (quien hizo la petición)
# ------------------------------------------------------------
@app.get("/user/me")
async def me(user: User = Depends(current_user)):
    return user

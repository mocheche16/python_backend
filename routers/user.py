# ============================================================
# ROUTER: Usuarios
# ============================================================
# CRUD completo de usuarios con operaciones:
#   GET    -> Listar, filtrar, contar y obtener por ID
#   POST   -> Crear
#   DELETE -> Eliminar
# ============================================================

from typing import List
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

# Configuración del router sin prefijo (rutas directas)
router_user = APIRouter(
    prefix="",
    tags=["users"],
    responses={404: {"description": "Usuario no encontrado"}},
)

# ------------------------------------------------------------
# MODELO: User
# Define la estructura de datos de un usuario usando Pydantic
# FastAPI valida automáticamente los datos contra este modelo
# ------------------------------------------------------------
class User(BaseModel):
    id: int
    name: str
    username: str
    url: str
    age: int

# Base de datos simulada (lista de usuarios en memoria)
users_list: List[User] = [
    User(id=1, name="Putin", username="La pampara", url="https://rusia.com", age=40),
    User(id=2, name="Trump", username="El mostro", url="https://EEUU.com", age=40),
    User(id=3, name="Kim jong", username="La bestia", url="https://NorthKorea.com", age=40),
]

# ------------------------------------------------------------
# FUNCION AUXILIAR: search_user
# Busca un usuario por su ID dentro de la lista
# Retorna el usuario si existe, o None si no se encuentra
# ------------------------------------------------------------
def search_user(user_id: int) -> User | None:
    for u in users_list:
        if u.id == user_id:
            return u
    return None

# ------------------------------------------------------------
# GET /usersclass
# Retorna la lista completa de usuarios
# ------------------------------------------------------------
@router_user.get(
    "/usersclass",
    summary="Listar usuarios",
    description="Permite obtener la lista completa de usuarios.",
)
async def usersclass():
    return users_list

# ------------------------------------------------------------
# GET /users/age?min_age=
# Filtra usuarios cuya edad sea mayor o igual a min_age
# min_age se pasa como query parameter en la URL
# ------------------------------------------------------------
@router_user.get(
    "/users/age",
    summary="Filtrar usuarios por edad mínima",
    description="Recibe un parámetro de consulta min_age y retorna los usuarios cuya edad sea mayor o igual a min_age.",
)
async def users_age(min_age: int):
    return [u for u in users_list if u.age >= min_age]

# ------------------------------------------------------------
# GET /users/count
# Retorna el número total de usuarios registrados
# ------------------------------------------------------------
@router_user.get(
    "/users/count",
    summary="Contar usuarios",
    description="Devuelve el total de usuarios actualmente guardados en users_list.",
)
async def users_count():
    return {"total_usuarios": len(users_list)}

# ------------------------------------------------------------
# GET /user/{id}
# Retorna un usuario específico según su ID
# ------------------------------------------------------------
@router_user.get(
    "/user/{id}",
    summary="Obtener usuario por id",
    description="Recibe un path parameter id y retorna el usuario correspondiente.",
)
async def get_user(id: int):
    user = search_user(id)
    if user is None:
        return {"error": "No se ha encontrado el usuario"}
    return user

# ------------------------------------------------------------
# POST /user
# Crea un nuevo usuario con los datos enviados en el body (JSON)
# - Validación: edad mínima 18
# - Validación: ID no debe estar repetido
# - status_code=201 indica "Creado exitosamente"
# ------------------------------------------------------------
@router_user.post(
    "/user",
    status_code=201,
    summary="Agregar Usuario",
    description="Permite la creación de usuarios nuevos a la base de datos",
)
async def create_user(user: User):
    if user.age < 18:
        raise HTTPException(status_code=400, detail="La edad mínima es 18")

    if search_user(user.id) is not None:
        raise HTTPException(status_code=404, detail="El usuario ya existe")

    users_list.append(user)
    return user

# ------------------------------------------------------------
# DELETE /user/{id}
# Elimina un usuario existente según su ID
# ------------------------------------------------------------
@router_user.delete(
    "/user/{id}",
    summary="Eliminar usuario",
    description="Elimina un usuario existente por id.",
)
async def delete_user(id: int):
    for i, u in enumerate(users_list):
        if u.id == id:
            eliminado = users_list.pop(i)
            return {"mensaje": "Usuario eliminado", "usuario_eliminado": eliminado.name}

    return {"error": "Usuario no encontrado"}

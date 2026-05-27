# ============================================================
# ROUTER: Usuarios
# ============================================================
# CRUD completo de usuarios con operaciones:
#   GET    -> Listar, filtrar, contar y obtener por ID
#   POST   -> Crear (con validaciones)
#   DELETE -> Eliminar
#
# CONCEPTOS DEMOSTRADOS:
# - Path parameters: /user/{id}
# - Query parameters: /users/age?min_age=18
# - Validación de datos con Pydantic y validación manual
# - Códigos de estado HTTP (201 Created, 400 Bad Request, 404 Not Found)
# ============================================================

from typing import List
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

# Configuración del router sin prefijo (rutas directas)
# prefix="" significa que las rutas se registran tal cual:
#   /usersclass, /users/age, /user/{id}, etc.
router_user = APIRouter(
    prefix="",
    tags=["users"],
    responses={404: {"description": "Usuario no encontrado"}},
)

# ------------------------------------------------------------
# MODELO: User
# Define la estructura de datos de un usuario usando Pydantic
# FastAPI valida automáticamente los datos contra este modelo
#
# Pydantic BaseModel:
#   - Valida tipos de datos automáticamente
#   - Genera esquemas JSON para la documentación
#   - Serializa/deserializa datos JSON
# ------------------------------------------------------------
class User(BaseModel):
    id: int         # Identificador único del usuario
    name: str       # Nombre real
    username: str   # Apodo o nombre de usuario
    url: str        # URL o sitio web
    age: int        # Edad (para validación de mayoría de edad)

# Base de datos simulada (lista de usuarios en memoria)
# Tipado con List[User] para mejor autocompletado y detección de errores
users_list: List[User] = [
    User(id=1, name="Putin", username="La pampara", url="https://rusia.com", age=40),
    User(id=2, name="Trump", username="El mostro", url="https://EEUU.com", age=40),
    User(id=3, name="Kim jong", username="La bestia", url="https://NorthKorea.com", age=40),
]

# ------------------------------------------------------------
# FUNCION AUXILIAR: search_user
# Busca un usuario por su ID dentro de la lista
# Retorna el usuario si existe, o None si no se encuentra
#
# Tipo de retorno: User | None (Union type, Python 3.10+)
# Indica que puede devolver un User o None
# ------------------------------------------------------------
def search_user(user_id: int) -> User | None:
    # Recorre la lista buscando por ID
    for u in users_list:
        if u.id == user_id:
            return u
    return None

# ------------------------------------------------------------
# GET /usersclass
# Retorna la lista completa de usuarios
# FastAPI serializa la lista de objetos Pydantic a JSON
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
#
# Query parameter: parámetro en la URL después de "?"
#   - Ej: /users/age?min_age=18
#   - Se declara como parámetro de la función directamente
#   - FastAPI lo extrae automáticamente de la URL
# ------------------------------------------------------------
@router_user.get(
    "/users/age",
    summary="Filtrar usuarios por edad mínima",
    description="Recibe un parámetro de consulta min_age y retorna los usuarios cuya edad sea mayor o igual a min_age.",
)
async def users_age(min_age: int):
    # List comprehension: filtra usuarios que cumplen la condición
    # Equivalente a: for u in users_list: if u.age >= min_age: resultado.append(u)
    return [u for u in users_list if u.age >= min_age]

# ------------------------------------------------------------
# GET /users/count
# Retorna el número total de usuarios registrados
# len() obtiene la longitud de la lista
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
# Path parameter: {id} se extrae de la URL
# - URL: /user/1  -> id = 1
# - URL: /user/5  -> id = 5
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
# El body se valida automáticamente contra el modelo User
#
# Validaciones:
# 1. Edad mínima 18 (mayoría de edad)
# 2. ID no repetido (clave única)
#
# status_code=201: "201 Created" - recurso creado exitosamente
# Es el código estándar para respuestas de creación
# ------------------------------------------------------------
@router_user.post(
    "/user",
    status_code=201,
    summary="Agregar Usuario",
    description="Permite la creación de usuarios nuevos a la base de datos",
)
async def create_user(user: User):
    # Validación: edad mínima 18 años
    if user.age < 18:
        raise HTTPException(status_code=400, detail="La edad mínima es 18")

    # Validación: ID único (no debe existir otro usuario con el mismo ID)
    if search_user(user.id) is not None:
        raise HTTPException(status_code=404, detail="El usuario ya existe")

    # Agregar el usuario a la lista (simula INSERT en BD)
    users_list.append(user)
    return user

# ------------------------------------------------------------
# DELETE /user/{id}
# Elimina un usuario existente según su ID
#
# enumerate(): devuelve pares (índice, elemento)
# pop(i): elimina y retorna el elemento en la posición i
# Útil para eliminar elementos de una lista por su posición
# ------------------------------------------------------------
@router_user.delete(
    "/user/{id}",
    summary="Eliminar usuario",
    description="Elimina un usuario existente por id.",
)
async def delete_user(id: int):
    # Recorrer la lista con enumerate para obtener índice y elemento
    for i, u in enumerate(users_list):
        if u.id == id:
            # pop(i) elimina el elemento en la posición i
            eliminado = users_list.pop(i)
            return {"mensaje": "Usuario eliminado", "usuario_eliminado": eliminado.name}

    return {"error": "Usuario no encontrado"}

# ============================================================
# ROUTER: Productos
# ============================================================
# Los routers permiten organizar las rutas en módulos separados
# para no tener que iniciar un servidor por cada archivo.
# Luego se importan y registran en main.py con include_router()
#
# CONCEPTOS DEMOSTRADOS:
# - APIRouter con prefijo y tags
# - Path parameters (parámetros en la URL)
# - Listas como base de datos simulada
# - Respuesta JSON automática
# ============================================================

from fastapi import APIRouter

# APIRouter permite definir rutas agrupadas bajo un prefijo común
# - prefix="/productos": todas las rutas del router comienzan con /productos
#   Ej: /productos/ , /productos/1, /productos/2
# - responses: personaliza la respuesta HTTP para errores comunes
#   (se refleja en la documentación OpenAPI/Swagger)
# - tags: agrupa los endpoints en la documentación automática (Swagger)
#   Agrupa visualmente las rutas relacionadas en la interfaz Swagger
router_products = APIRouter(prefix="/productos", responses={404: {"description": "Producto no encontrado"}}, tags = ["productos"])

# Base de datos simulada (lista en memoria)
# En un proyecto real, estos datos se almacenarían en una BD
# con consultas SQL o un ORM como SQLAlchemy
productos_lista = ["Producto 1", "Producto 2", "Producto 3", "Producto 4"]

# ------------------------------------------------------------
# GET /productos/
# Retorna la lista completa de productos
# FastAPI convierte automáticamente la lista Python a JSON
# (serialización automática de tipos básicos)
# ------------------------------------------------------------
@router_products.get("/")
async def producto():
    return productos_lista

# ------------------------------------------------------------
# GET /productos/{id}
# Retorna un producto específico según su índice en la lista
# El parámetro {id} se captura como path parameter
#
# Path parameter: parte variable de la URL que se extrae
# y se pasa como argumento a la función
#   - URL: /productos/2  -> id = 2
#   - URL: /productos/0  -> id = 0
#
# FastAPI convierte el tipo automáticamente (str -> int)
# y valida que sea un entero válido
# ------------------------------------------------------------
@router_products.get("/{id}")
async def productos_por_id(id:int):
    return productos_lista[id]

# ============================================================
# ROUTER: Productos
# ============================================================
# Los routers permiten organizar las rutas en módulos separados
# para no tener que iniciar un servidor por cada archivo.
# Luego se importan y registran en main.py con include_router()
# ============================================================

from fastapi import APIRouter

# APIRouter permite definir rutas agrupadas bajo un prefijo común
# - prefix: todas las rutas del router comenzarán con "productos"
# - responses: personaliza la respuesta HTTP para errores comunes
# - tags: agrupa los endpoints en la documentación automática (Swagger)
router_products = APIRouter(prefix="/productos", responses={404: {"description": "Producto no encontrado"}}, tags = ["productos"])

# Base de datos simulada (lista en memoria)
productos_lista = ["Producto 1", "Producto 2", "Producto 3", "Producto 4"]

# ------------------------------------------------------------
# GET /productos/
# Retorna la lista completa de productos
# ------------------------------------------------------------
@router_products.get("/")
async def producto():
    return productos_lista

# ------------------------------------------------------------
# GET /productos/{id}
# Retorna un producto específico según su índice en la lista
# El parámetro {id} se captura como path parameter
# ------------------------------------------------------------
@router_products.get("/{id}")
async def productos_por_id(id:int):
    return productos_lista[id]

# ============================================================
# ROUTER: Categorías
# ============================================================
# Endpoints para listar y consultar categorías
# Demuestra:
#   - Uso de APIRouter con prefijo
#   - Path parameters con validación manual
#   - Personalización de respuestas HTTP para errores
#   - Documentación automática con summary y description
# ============================================================

from fastapi import APIRouter, HTTPException

# APIRouter con configuración avanzada:
# - prefix="/categorias": todas las rutas empiezan con /categorias
# - tags=["categorias"]: agrupación en la documentación Swagger
# - responses={404: ...}: personaliza la respuesta para error 404
#   Esto aparece en la documentación OpenAPI automática
router_categorias = APIRouter(
    prefix="/categorias",
    tags=["categorias"],
    responses={404: {"description": "Categoría no encontrada"}},
)

# Lista en memoria con las categorías disponibles
# En una aplicación real, esto vendría de una base de datos
categorias_lista = ["Electrónica", "Ropa", "Hogar"]

# ------------------------------------------------------------
# GET /categorias/
# Retorna la lista completa de categorías
# FastAPI convierte automáticamente la lista a JSON
# ------------------------------------------------------------
@router_categorias.get(
    "/",
    summary="Listar categorías",
    description="Retorna la lista de categorías disponibles.",
)
async def listar_categorias():
    return categorias_lista

# ------------------------------------------------------------
# GET /categorias/{id}
# Retorna una categoría según su posición (índice) en la lista
# Incluye validación para índices fuera de rango
#
# Parámetro: id (int) se extrae de la URL como path parameter
#   - FastAPI convierte automáticamente el string a entero
#   - Si no es un número válido, devuelve 422 (validation error)
#
# Validación manual del índice:
#   - id < 0: índice negativo no es válido
#   - id >= len(lista): índice fuera del rango de la lista
#   - HTTPException con status_code=404 (Not Found)
# ------------------------------------------------------------
@router_categorias.get(
    "/{id}",
    summary="Obtener categoría por índice",
    description="Recibe un id (entero) y retorna la categoría que ocupa esa posición en la lista.",
)
async def categoria_por_id(id: int):
    # Validación: el índice debe estar dentro del rango de la lista
    if id < 0 or id >= len(categorias_lista):
        # HTTPException: lanza un error HTTP con:
        # - status_code: código de estado (404 = No encontrado)
        # - detail: mensaje descriptivo del error
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    # Si pasa la validación, retorna el elemento en la posición indicada
    return categorias_lista[id]

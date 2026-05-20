# ============================================================
# ROUTER: Categorías
# ============================================================
# Endpoints para listar y consultar categorías
# ============================================================

from fastapi import APIRouter, HTTPException

# Router con prefijo "/categorias"
router_categorias = APIRouter(
    prefix="/categorias",
    tags=["categorias"],
    responses={404: {"description": "Categoría no encontrada"}},
)

# Lista en memoria con las categorías disponibles
categorias_lista = ["Electrónica", "Ropa", "Hogar"]

# ------------------------------------------------------------
# GET /categorias/
# Retorna la lista completa de categorías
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
# ------------------------------------------------------------
@router_categorias.get(
    "/{id}",
    summary="Obtener categoría por índice",
    description="Recibe un id (entero) y retorna la categoría que ocupa esa posición en la lista.",
)
async def categoria_por_id(id: int):
    if id < 0 or id >= len(categorias_lista):
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return categorias_lista[id]

from fastapi import APIRouter, HTTPException

router_categorias = APIRouter(
    prefix="/categorias",
    tags=["categorias"],
    responses={404: {"description": "Categoría no encontrada"}},
)

categorias_lista = ["Electrónica", "Ropa", "Hogar"]


@router_categorias.get(
    "/",
    summary="Listar categorías",
    description="Retorna la lista de categorías disponibles.",
)
async def listar_categorias():
    return categorias_lista


@router_categorias.get(
    "/{id}",
    summary="Obtener categoría por índice",
    description="Recibe un id (entero) y retorna la categoría que ocupa esa posición en la lista.",
)
async def categoria_por_id(id: int):
    # Asumimos que id es un índice (0-based), según el enunciado "posición en la lista"
    if id < 0 or id >= len(categorias_lista):
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return categorias_lista[id]


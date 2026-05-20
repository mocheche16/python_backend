#!Routers
#Para no iniciar un servidor por archivo, vamos a enrutar tods a main

#* Importamos APIRouter de FastAPI
from fastapi import APIRouter

#* El atributo prefix se usa cuando definimos un router y todas las rutas van a compartir el mismo prefijo
#* El atributo responses agregamos el codigo de estado en caso de fallo para documentar y personalizar las posibles respuestas HTTP que devolvemos en el endpoint

router_products = APIRouter(prefix="productos", responses={404: {"description": "Producto no encontrado"}}, tags = ["productos"])

productos_lista = ["Producto 1", "Producto 2", "Producto 3", "Producto 4"]

@router_products.get("/")
async def producto():
    return productos_lista

@router_products.get("/{id}")
async def productos_por_id(id:int):
    return productos_por_id[id]
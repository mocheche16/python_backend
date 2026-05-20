#!      pip install "fastapi[standard]"
#!      py -m pip install "fastapi[standard]"
#!      python -m pip install "fastapi[standard]"

#Importamos la biblioteca FastAPI que instalamos
from fastapi import FastAPI

#Creamos una instancia de la clase FastAPI
#Esta isntancia "app" será nuestra aplicación princiapl y contendrá todas las rutas y configuraciones
app = FastAPI()

#Llamamos nuestra aplicación con el decorador @
#Vamos a realizar una petición HTTP GET a la ruta "/"
@app.get("/")
#El async nos permite atender varias solicitudes al tiempo, ejemplo las notificaciones de instagram

#El GET es todo lo quie hacemos cuando vamos a un explorador y llamamos una web
async def principal():
    #La funcion devuelve un diccionario (JSON) cuando el usuario haga la petición
    return {"hola":"mostro"}

#*      fastapi dev main.py
#*      py -m fastapi dev main.py
#*      python -m fastapi dev main.py


#!Tipos de peticiones HTTP
#POST: Para crear datos
#GET: Para leer datos
#PUT: Para actualizar datos
#DELETE: Para eliminar datos

@app.get("/url")
async def url():
    return {"url":"https://google.com&quot;"}


#!ROUTERS
from routers.productos import router_products
from routers.user import router_user
from routers.categorias import router_categorias


#* Routers, llamamos al contenido completo de la API
#* No incluimos el "@" porque no estamos haciendo una petición
app.include_router(router_products)
app.include_router(router_user)
app.include_router(router_categorias)




#! Recursos Estaticos

#* Vamos a exponer recursos estaticos, imagenes, documentos etc...

#* Importamos el submodulo staticfiles de FastAPI para servir archivos
from fastapi.staticfiles import StaticFiles

#* StaticFiles(directory="static") indica que los archivos se van a alojar desde la carpeta llamada "static"

#* name="static" es un identificador interno opcional, para la documentación

#* La funcion mount() se utiliza para montar aplicaciones o directorios estaticos dentro de nuestra aplicacion principal
app.mount("/static", StaticFiles(directory = "static",name = "static"))

#? http://127.0.0.1:8000/static/images/Bajo.webp
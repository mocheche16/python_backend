# ============================================================
# INSTALACION
# ============================================================
# Comandos para instalar FastAPI con todas sus dependencias:
#   pip install "fastapi[standard]"
#   py -m pip install "fastapi[standard]"
#   python -m pip install "fastapi[standard]"
#
# Comandos para ejecutar el servidor de desarrollo:
#   fastapi dev main.py
#   py -m fastapi dev main.py
#   python -m fastapi dev main.py
# ============================================================

# Importamos la clase FastAPI desde el framework
# FastAPI es un framework web moderno y rápido (de alto rendimiento)
# basado en Starlette y Pydantic para construir APIs con Python
from fastapi import FastAPI

# Creamos la instancia principal de la aplicación
# "app" será el núcleo de la API y contendrá todas las rutas y configuraciones
# FastAPI() acepta parámetros como title, description, version para documentación
app = FastAPI()

# ------------------------------------------------------------
# ENDPOINT: Raíz "/"
# GET: Método HTTP usado al navegar a una URL desde el navegador
# async: Permite manejar múltiples solicitudes de forma concurrente
#        (asincronía) sin bloquear el servidor
# ------------------------------------------------------------
@app.get("/")
async def principal():
    # Retorna un diccionario que FastAPI convierte automáticamente a JSON
    # FastAPI usa response_model internamente para serializar la respuesta
    return {"hola":"mostro"}

# ------------------------------------------------------------
# ENDPOINT: "/url"
# Retorna un objeto JSON con una URL de ejemplo
# ------------------------------------------------------------
@app.get("/url")
async def url():
    return {"url":"https://google.com"}

# ------------------------------------------------------------
# ROUTERS (sub-módulos)
# Importamos los routers definidos en archivos separados
# para mantener el código organizado por funcionalidad
# (principio de separación de responsabilidades)
# ------------------------------------------------------------
from routers.productos import router_products
from routers.user import router_user
from routers.categorias import router_categorias
from routers.basic_auth_user import router_auth
from routers.books import router_books

# Vinculamos cada router a la aplicación principal
# include_router() registra todas las rutas del router en la app
# Importante: router_auth va ANTES que router_user
# porque ambos tienen rutas que empiezan con /user/
# FastAPI evalúa las rutas en orden de registro:
# - /user/me (de auth) se registra primero
# - /user/{id} (de user) se registra después
# Si el orden fuera inverso, "/me" se interpretaría como un {id}
@app.include_router(router_auth)
@app.include_router(router_products)
@app.include_router(router_user)
@app.include_router(router_categorias)
@app.include_router(router_books)

# ------------------------------------------------------------
# RECURSOS ESTATICOS
# Exponemos archivos estáticos (imágenes, documentos, etc.)
# desde la carpeta "static" para que sean accesibles via HTTP
# ------------------------------------------------------------
from fastapi.staticfiles import StaticFiles

# mount() monta un subdirectorio estático dentro de la app
# Funciona como un "mini servidor web" dentro de FastAPI
# - "/static" es la ruta URL base para acceder a los archivos
# - directory="static" es la carpeta física en el proyecto
# - name="static" es un identificador interno (opcional)
app.mount("/static", StaticFiles(directory = "static"))

# URL de ejemplo para acceder a un recurso estático:
# http://127.0.0.1:8000/static/images/Bajo.webp

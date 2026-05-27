# ============================================================
# ROUTER: Libros
# ============================================================
# CRUD completo de libros con soporte para imagenes
# GET (publico), POST, PUT, PATCH, DELETE (protegidos)
#
# CRUD = Create (POST), Read (GET), Update (PUT/PATCH), Delete (DELETE)
# PUT reemplaza todo el recurso, PATCH actualiza campos específicos
# ============================================================

import os      # Para manejo de rutas de archivos y extensiones
import time    # Para generar nombres únicos con timestamp
from typing import List

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, status
from pydantic import BaseModel

# Importamos la dependencia de autenticación desde el router de auth
from routers.basic_auth_user import current_user, User

# prefix="/books": todas las rutas aquí empezarán con /books
# tags=["books"]: agrupa los endpoints en la documentación Swagger
router_books = APIRouter(prefix="/books", tags=["books"])

# ------------------------------------------------------------
# MODELOS Pydantic
# Book: Modelo completo con validación de tipos
#   - id: int (identificador único)
#   - title: str (título del libro)
#   - author: str (autor)
#   - description: str | None (campo opcional)
#   - price: float (precio con decimales)
#   - year: int (año de publicación)
#   - image_url: str | None (URL de la imagen, opcional)
#
# BookUpdate: Modelo para actualización parcial (PATCH)
#   Todos los campos son opcionales (| None)
#   Solo se actualizan los campos enviados
# ------------------------------------------------------------
class Book(BaseModel):
    id: int
    title: str
    author: str
    description: str | None = None
    price: float
    year: int
    image_url: str | None = None

class BookUpdate(BaseModel):
    title: str | None = None
    author: str | None = None
    description: str | None = None
    price: float | None = None
    year: int | None = None

# ------------------------------------------------------------
# BASE DE DATOS SIMULADA
# Lista de objetos Book en memoria
# En producción se reemplazaría por una base de datos real
# con consultas SQL o un ORM como SQLAlchemy
# ------------------------------------------------------------
books_db: List[Book] = [
    Book(id=1, title="El gato y su soledad", author="Anonimo",
         description="Una historia sobre la soledad y los gatos",
         price=25.99, year=2023,
         image_url="/static/images/El gato y su soledad.png"),
    Book(id=2, title="El pasado nunca olvida", author="Anonimo",
         description="Un viaje a traves del tiempo y los recuerdos",
         price=19.99, year=2024,
         image_url="/static/images/El pasado nunca olvida.png"),
    Book(id=3, title="Habita la Sombra", author="Anonimo",
         description="Misterio y oscuridad en cada pagina",
         price=22.50, year=2024,
         image_url="/static/images/Habita la Sombra.png"),
    Book(id=4, title="La daga sin nombre", author="Anonimo",
         description="Aventura y fantasia en un mundo desconocido",
         price=30.00, year=2025,
         image_url="/static/images/La daga sin nombre.png"),
    Book(id=5, title="Mi portada del libro", author="Anonimo",
         description="Un libro sobre la creacion de portadas",
         price=15.00, year=2024,
         image_url="/static/images/Mi portada del libro.png"),
    Book(id=6, title="No me dejes", author="Anonimo",
         description="Una historia de amor y despedida",
         price=18.75, year=2025,
         image_url="/static/images/No me dejes.png"),
    Book(id=7, title="Penelope of sparta", author="Anonimo",
         description="La mitologia griega cobra vida",
         price=27.99, year=2024,
         image_url="/static/images/Penelope of sparta.png"),
]

# last_id: Variable para control de IDs auto-incrementables
# (aunque actualmente se asignan manualmente)
last_id = 7

# ------------------------------------------------------------
# FUNCION AUXILIAR: search_book
# Busca un libro por su ID en la lista
# Utiliza un bucle for con retorno temprano (early return)
# Es más eficiente que filter() para listas pequeñas
# ------------------------------------------------------------
def search_book(book_id: int) -> Book | None:
    for b in books_db:
        if b.id == book_id:
            return b
    return None

# ------------------------------------------------------------
# GET /books/  (PUBLICO)
# Endpoint público: no requiere autenticación
# Retorna la lista completa de libros en formato JSON
# FastAPI serializa automáticamente los objetos Pydantic
# ------------------------------------------------------------
@router_books.get("/")
async def list_books():
    return books_db

# ------------------------------------------------------------
# GET /books/{id}  (PUBLICO)
# Path parameter: {id} se extrae de la URL
# FastAPI valida que sea un entero automáticamente
# Si no encuentra el libro, lanza HTTP 404
# ------------------------------------------------------------
@router_books.get("/{id}")
async def get_book(id: int):
    book = search_book(id)
    if not book:
        raise HTTPException(status_code=404, detail="Libro no encontrado")
    return book

# ------------------------------------------------------------
# POST /books/  (PROTEGIDO)
# Requiere autenticación: user: User = Depends(current_user)
# Crea un nuevo libro validando que el ID no exista
# status_code=201: Código HTTP "Created"
# ------------------------------------------------------------
@router_books.post("/", status_code=201)
async def create_book(book: Book, user: User = Depends(current_user)):
    if search_book(book.id):
        raise HTTPException(status_code=400, detail="El ID del libro ya existe")
    books_db.append(book)
    return book

# ------------------------------------------------------------
# PUT /books/{id}  (PROTEGIDO)
# PUT: Reemplaza COMPLETAMENTE el recurso existente
# A diferencia de PATCH, PUT envía el objeto completo
# Si no existe el libro, devuelve 404
# ------------------------------------------------------------
@router_books.put("/{id}")
async def update_book(id: int, book: Book, user: User = Depends(current_user)):
    for i, b in enumerate(books_db):
        if b.id == id:
            books_db[i] = book
            return book
    raise HTTPException(status_code=404, detail="Libro no encontrado")

# ------------------------------------------------------------
# PATCH /books/{id}  (PROTEGIDO)
# PATCH: Actualización PARCIAL del recurso
# BookUpdate tiene todos los campos opcionales
# exclude_unset=True: solo incluye los campos que el cliente envió
# model_dump(): convierte Pydantic a diccionario
# Luego se crea un nuevo Book con los datos combinados
# ------------------------------------------------------------
@router_books.patch("/{id}")
async def partial_update_book(id: int, updates: BookUpdate, user: User = Depends(current_user)):
    for i, b in enumerate(books_db):
        if b.id == id:
            # Obtener datos actuales del libro
            data = b.model_dump()
            # Obtener solo los campos enviados en la solicitud
            update_data = updates.model_dump(exclude_unset=True)
            # Combinar: los campos nuevos reemplazan a los antiguos
            data.update(update_data)
            # Crear nuevo objeto Book con los datos actualizados
            books_db[i] = Book(**data)
            return books_db[i]
    raise HTTPException(status_code=404, detail="Libro no encontrado")

# ------------------------------------------------------------
# DELETE /books/{id}  (PROTEGIDO)
# Elimina un libro por su ID
# pop(i): elimina y retorna el elemento en la posición i
# Retorna confirmación con el título del libro eliminado
# ------------------------------------------------------------
@router_books.delete("/{id}")
async def delete_book(id: int, user: User = Depends(current_user)):
    for i, b in enumerate(books_db):
        if b.id == id:
            deleted = books_db.pop(i)
            return {"mensaje": "Libro eliminado", "libro_eliminado": deleted.title}
    raise HTTPException(status_code=404, detail="Libro no encontrado")

# ------------------------------------------------------------
# POST /books/{id}/image  (PROTEGIDO)
# Sube una imagen para el libro y la guarda en static/images/
#
# UploadFile: Tipo de FastAPI para archivos subidos
# File(...): Indica que el parámetro es un archivo obligatorio
#
# Validaciones de seguridad:
#   1. Solo extensiones permitidas (evita ejecución de scripts)
#   2. Nombre único con timestamp (evita colisiones y sobrescritura)
#   3. Escritura en modo binario (wb)
# ------------------------------------------------------------
@router_books.post("/{id}/image")
async def upload_book_image(id: int, file: UploadFile = File(...), user: User = Depends(current_user)):
    # Verificar que el libro existe
    book = search_book(id)
    if not book:
        raise HTTPException(status_code=404, detail="Libro no encontrado")

    # Validar extensión del archivo
    # os.path.splitext separa nombre y extensión
    # .lower() para comparación case-insensitive
    ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}
    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail=f"Formato no permitido: {ext}. Usa: {', '.join(ALLOWED_EXTENSIONS)}")

    # Generar nombre único con timestamp (segundos desde 1970)
    safe_name = f"book_{id}_{int(time.time())}{ext}"
    save_path = os.path.join("static", "images", safe_name)

    # Leer el contenido del archivo subido (asincrónicamente)
    content = await file.read()
    # Escribir el archivo en el disco (síncrono)
    with open(save_path, "wb") as f:
        f.write(content)

    # Construir la URL pública para acceder a la imagen
    image_url = f"/static/images/{safe_name}"

    # Actualizar el campo image_url del libro
    # Usamos ** (unpacking) para combinar diccionarios
    for i, b in enumerate(books_db):
        if b.id == id:
            books_db[i] = Book(**{**b.model_dump(), "image_url": image_url})
            return books_db[i]

    raise HTTPException(status_code=404, detail="Libro no encontrado")

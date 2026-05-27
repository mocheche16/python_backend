# ============================================================
# ROUTER: Libros
# ============================================================
# CRUD completo de libros con soporte para imagenes
# GET (publico), POST, PUT, PATCH, DELETE (protegidos)
# ============================================================

import os
import time
from typing import List

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, status
from pydantic import BaseModel

from routers.basic_auth_user import current_user, User

router_books = APIRouter(prefix="/books", tags=["books"])

# ------------------------------------------------------------
# MODELOS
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

last_id = 7

# ------------------------------------------------------------
# FUNCION AUXILIAR
# ------------------------------------------------------------
def search_book(book_id: int) -> Book | None:
    for b in books_db:
        if b.id == book_id:
            return b
    return None

# ------------------------------------------------------------
# GET /books/  (PUBLICO)
# ------------------------------------------------------------
@router_books.get("/")
async def list_books():
    return books_db

# ------------------------------------------------------------
# GET /books/{id}  (PUBLICO)
# ------------------------------------------------------------
@router_books.get("/{id}")
async def get_book(id: int):
    book = search_book(id)
    if not book:
        raise HTTPException(status_code=404, detail="Libro no encontrado")
    return book

# ------------------------------------------------------------
# POST /books/  (PROTEGIDO)
# ------------------------------------------------------------
@router_books.post("/", status_code=201)
async def create_book(book: Book, user: User = Depends(current_user)):
    if search_book(book.id):
        raise HTTPException(status_code=400, detail="El ID del libro ya existe")
    books_db.append(book)
    return book

# ------------------------------------------------------------
# PUT /books/{id}  (PROTEGIDO)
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
# ------------------------------------------------------------
@router_books.patch("/{id}")
async def partial_update_book(id: int, updates: BookUpdate, user: User = Depends(current_user)):
    for i, b in enumerate(books_db):
        if b.id == id:
            data = b.model_dump()
            update_data = updates.model_dump(exclude_unset=True)
            data.update(update_data)
            books_db[i] = Book(**data)
            return books_db[i]
    raise HTTPException(status_code=404, detail="Libro no encontrado")

# ------------------------------------------------------------
# DELETE /books/{id}  (PROTEGIDO)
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
# ------------------------------------------------------------
@router_books.post("/{id}/image")
async def upload_book_image(id: int, file: UploadFile = File(...), user: User = Depends(current_user)):
    book = search_book(id)
    if not book:
        raise HTTPException(status_code=404, detail="Libro no encontrado")

    ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}
    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail=f"Formato no permitido: {ext}. Usa: {', '.join(ALLOWED_EXTENSIONS)}")

    safe_name = f"book_{id}_{int(time.time())}{ext}"
    save_path = os.path.join("static", "images", safe_name)

    content = await file.read()
    with open(save_path, "wb") as f:
        f.write(content)

    image_url = f"/static/images/{safe_name}"

    for i, b in enumerate(books_db):
        if b.id == id:
            books_db[i] = Book(**{**b.model_dump(), "image_url": image_url})
            return books_db[i]

    raise HTTPException(status_code=404, detail="Libro no encontrado")

# Python Backend - FastAPI

API REST desarrollada con **FastAPI** como proyecto de aprendizaje del SENA ADSO 3170247.

## Tecnologías

- **Python 3.12+**
- **FastAPI** — Framework web moderno y rápido
- **Pydantic** — Validación de datos con modelos tipados
- **Uvicorn** — Servidor ASGI
- **OAuth2 (Password Bearer)** — Autenticación por token

## Estructura del proyecto

```
.
├── main.py                      # Entry point de la aplicación
├── routers/
│   ├── productos.py             # CRUD de productos
│   ├── user.py                  # CRUD de usuarios con filtros
│   ├── categorias.py            # Listado de categorías
│   ├── basic_auth_user.py       # Autenticación OAuth2 con Bearer token (por email)
│   └── books.py                 # CRUD completo de libros con imágenes
├── static/
│   └── images/
│       ├── Bajo.webp
│       ├── El gato y su soledad.png
│       ├── El pasado nunca olvida.png
│       ├── Habita la Sombra.png
│       ├── La daga sin nombre.png
│       ├── Mi portada del libro.png
│       ├── No me dejes.png
│       └── Penelope of sparta.png
└── .gitignore
```

## Instalación y ejecución

```bash
pip install "fastapi[standard]"
fastapi dev main.py
```

O alternativamente:

```bash
python -m pip install "fastapi[standard]"
python -m fastapi dev main.py
```

## Endpoints

### Rutas principales (`main.py`)

| Método | Ruta      | Descripción               |
|--------|-----------|---------------------------|
| GET    | `/`       | Mensaje de bienvenida     |
| GET    | `/url`    | Retorna una URL de ejemplo|

### Productos (`/productos`)

| Método | Ruta           | Descripción                    |
|--------|----------------|--------------------------------|
| GET    | `/productos/`  | Lista todos los productos      |
| GET    | `/productos/{id}` | Obtiene un producto por índice|

### Usuarios (`/user`)

| Método | Ruta              | Descripción                      |
|--------|-------------------|----------------------------------|
| GET    | `/usersclass`     | Lista todos los usuarios         |
| GET    | `/users/age`      | Filtra usuarios por edad mínima  |
| GET    | `/users/count`    | Cuenta total de usuarios         |
| GET    | `/user/{id}`      | Obtiene un usuario por ID        |
| POST   | `/user`           | Crea un nuevo usuario            |
| DELETE | `/user/{id}`      | Elimina un usuario por ID        |

### Categorías (`/categorias`)

| Método | Ruta               | Descripción                         |
|--------|--------------------|-------------------------------------|
| GET    | `/categorias/`     | Lista todas las categorías          |
| GET    | `/categorias/{id}` | Obtiene una categoría por índice    |

### Autenticación (Auth por email)

| Método | Ruta          | Descripción                           | Auth |
|--------|---------------|---------------------------------------|------|
| POST   | `/register`   | Registro de nuevo usuario (email único)| ❌   |
| POST   | `/login`      | Inicio de sesión con email y password  | ❌   |
| GET    | `/user/me`    | Perfil del usuario autenticado         | ✅   |

> El login retorna un **Bearer token** (el email del usuario).  
> El registro valida que el **email no esté duplicado** y que la **contraseña tenga al menos 6 caracteres**.

### Libros (`/books`)

| Método | Ruta                | Descripción                           | Auth |
|--------|---------------------|---------------------------------------|------|
| GET    | `/books/`           | Lista todos los libros                | ❌   |
| GET    | `/books/{id}`       | Obtiene un libro por ID               | ❌   |
| POST   | `/books/`           | Crea un nuevo libro                   | ✅   |
| PUT    | `/books/{id}`       | Reemplaza un libro completo           | ✅   |
| PATCH  | `/books/{id}`       | Actualización parcial de un libro     | ✅   |
| DELETE | `/books/{id}`       | Elimina un libro por ID               | ✅   |
| POST   | `/books/{id}/image` | Sube una imagen para el libro         | ✅   |

> Formatos de imagen permitidos: `.jpg`, `.jpeg`, `.png`, `.webp`.  
> Las imágenes se guardan en `static/images/` y se sirven desde `/static/`.

## Documentación interactiva

Una vez ejecutando el servidor, acceder a:

- **Swagger UI:** http://127.0.0.1:8000/docs
- **Redoc:** http://127.0.0.1:8000/redoc

## Recursos estáticos

Las imágenes y archivos estáticos se sirven desde la carpeta `static/`:

```
http://127.0.0.1:8000/static/images/Bajo.webp
http://127.0.0.1:8000/static/images/El gato y su soledad.png
http://127.0.0.1:8000/static/images/Habita la Sombra.png
```

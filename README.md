# Python Backend - FastAPI

API REST desarrollada con **FastAPI** como proyecto de aprendizaje del SENA ADSO 3170247.

## Tecnologías

- **Python 3.12+**
- **FastAPI** — Framework web moderno y rápido
- **Pydantic** — Validación de datos con modelos tipados
- **Uvicorn** — Servidor ASGI

## Estructura del proyecto

```
.
├── main.py                      # Entry point de la aplicación
├── routers/
│   ├── productos.py             # CRUD de productos
│   ├── user.py                  # CRUD de usuarios con filtros
│   ├── categorias.py            # Listado de categorías
│   └── basic_auth_user.py       # Autenticación OAuth2 con Bearer token
├── static/
│   └── images/
│       └── Bajo.webp            # Recurso estático de ejemplo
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

### Usuarios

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

### Autenticación (`basic_auth_user.py`)

| Método | Ruta       | Descripción                |
|--------|------------|----------------------------|
| POST   | `/login`   | Inicio de sesión (Bearer)  |
| GET    | `/user/me` | Perfil del usuario actual  |

## Documentación interactiva

Una vez ejecutando el servidor, acceder a:

- **Swagger UI:** http://127.0.0.1:8000/docs
- **Redoc:** http://127.0.0.1:8000/redoc

## Recursos estáticos

Las imágenes y archivos estáticos se sirven desde la carpeta `static/`:

```
http://127.0.0.1:8000/static/images/Bajo.webp
```

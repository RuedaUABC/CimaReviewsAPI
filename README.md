# CimaReviews API

API RESTful para la aplicación de reseñas de negocios alimenticios CimaReviews. Construida con **FastAPI** y **Python**, proporciona endpoints para gestión de usuarios, negocios, reseñas, reportes y eventos.

## Características

- ✅ **Autenticación JWT** - Segura y stateless
- ✅ **Documentación automática** - Swagger UI y ReDoc
- ✅ **Validación de datos** - Con Pydantic
- ✅ **Async/Await** - Alto rendimiento
- ✅ **Base de datos** - SQLite
- ✅ **Caché** - Redis para datos frecuentes
- ✅ **Rate limiting** - Protección contra abusos
- ✅ **Manejo de archivos** - Subida de imágenes a S3/CDN
- ✅ **Geolocalización** - Búsqueda por proximidad
- ✅ **Tests** - Cobertura > 80%

## Requisitos Previos

- **Python**: >=3.10
- **SQLite**: >= 3.53.1
- **Redis**: >=6.0 (opcional para caché)
- **Docker** y **Docker Compose** (para desarrollo)

## Instalación Rápida

### Usando Docker (Recomendado)

```bash
# Clonar el repositorio
git clone https://github.com/tuusuario/cimareviews-api.git
cd cimareviews-api

# Copiar variables de entorno
cp .env.example .env

# Levantar servicios
docker-compose up -d

# Ejecutar migraciones
docker-compose exec api alembic upgrade head

# Cargar datos iniciales
docker-compose exec api python scripts/seed_data.py
```

### Instalación Local

```bash
# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
# o
venv\Scripts\activate  # Windows

# Instalar dependencias
pip install -r requirements.txt

# Configurar base de datos
createdb cimareviews_db
psql -d cimareviews_db -c "CREATE EXTENSION postgis;"

# Configurar variables de entorno
cp .env.example .env
# Editar .env con tus configuraciones

# Ejecutar migraciones
alembic upgrade head

# Iniciar servidor de desarrollo
uvicorn app.main:app --reload --port 8000
```

## Estructura del Proyecto

```
cimareviews-api/
├── app/
│   ├── __init__.py
│   ├── main.py                 # Punto de entrada de la app
│   ├── config.py               # Configuración (env vars)
│   │
│   ├── api/                    # Capa de rutas/endpoints
│   │   ├── __init__.py
│   │   ├── dependencies.py     # Dependencias comunes (auth, DB)
│   │   ├── v1/                 # Versión 1 de la API
│   │   │   ├── __init__.py
│   │   │   ├── auth.py         # /auth endpoints
│   │   │   ├── users.py        # /users endpoints
│   │   │   ├── businesses.py   # /businesses endpoints
│   │   │   ├── reviews.py      # /reviews endpoints
│   │   │   ├── reports.py      # /reports endpoints
│   │   │   └── events.py       # /events endpoints
│   │   │
│   │   └── deps/               # Dependencias reutilizables
│   │       ├── auth.py         # get_current_user, etc.
│   │       ├── database.py     # get_db_session
│   │       └── pagination.py   # pagination params
│   │
│   ├── core/                   # Núcleo de la app
│   │   ├── __init__.py
│   │   ├── security.py         # JWT, hashing, etc.
│   │   ├── email.py            # Envío de emails
│   │   ├── upload.py           # Manejo de archivos (S3)
│   │   └── geolocation.py      # Funciones geoespaciales
│   │
│   ├── models/                 # Modelos SQLAlchemy (DB)
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── user.py
│   │   ├── business.py
│   │   ├── review.py
│   │   ├── report.py
│   │   └── event.py
│   │
│   ├── schemas/                # Schemas Pydantic (validación)
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── business.py
│   │   ├── review.py
│   │   ├── report.py
│   │   ├── event.py
│   │   └── common.py           # Pagination, responses
│   │
│   ├── services/               # Lógica de negocio
│   │   ├── __init__.py
│   │   ├── user_service.py
│   │   ├── business_service.py
│   │   ├── review_service.py
│   │   ├── report_service.py
│   │   └── event_service.py
│   │
│   ├── repositories/           # Acceso a datos
│   │   ├── __init__.py
│   │   ├── base.py             # CRUD base
│   │   ├── user_repository.py
│   │   ├── business_repository.py
│   │   ├── review_repository.py
│   │   ├── report_repository.py
│   │   └── event_repository.py
│   │
│   └── utils/                  # Utilidades
│       ├── __init__.py
│       ├── logger.py
│       ├── validators.py
│       └── formatters.py
│
├── migrations/                 # Migraciones Alembic
│   └── versions/
│
├── tests/                      # Pruebas
│   ├── __init__.py
│   ├── conftest.py             # Fixtures
│   ├── test_api/
│   │   ├── test_auth.py
│   │   ├── test_businesses.py
│   │   └── ...
│   ├── test_services/
│   └── test_repositories/
│
├── scripts/                    # Scripts útiles
│   ├── seed_data.py           # Datos de prueba
│   ├── backup_db.py
│   └── generate_docs.py
│
├── docker/
│   ├── Dockerfile
│   └── entrypoint.sh
│
├── requirements/
│   ├── base.txt               # Dependencias base
│   ├── dev.txt                # Desarrollo
│   └── prod.txt               # Producción
│
├── .env.example                # Variables de entorno ejemplo
├── .dockerignore
├── .gitignore
├── docker-compose.yml
├── alembic.ini                # Configuración migraciones
└── pyproject.toml             # Configuración del proyecto
```

## Modelos JSON (Compatibles con UML de Flutter)

### Convenciones Generales

- **Fechas**: Siempre ISO 8601 en UTC (`2025-01-15T10:30:00Z`)
- **Enumeraciones**: Strings en mayúsculas (`"ADMIN"`, `"PIZZA"`, `"PENDING"`)
- **Campos opcionales**: Se envían como `null` o se omiten
- **Arrays vacíos**: Preferir `[]` a `null`
- **IDs**: Formato UUID v4 o cadenas alfanuméricas
- **Nombres de campos**: `snake_case` en JSON (Flutter mapeará a `camelCase` con `@JsonKey`)
- **Relaciones**:
  - En peticiones POST/PUT se envían IDs (`"owner_id": "user_456"`)
  - En respuestas **detalladas** se pueden incluir objetos anidados
  - En respuestas **listadas** se devuelven solo IDs o se omiten objetos grandes

### User

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "name": "Ana García",
  "email": "ana@example.com",
  "roles": ["CUSTOMER", "SELLER"],
  "created_at": "2025-01-15T10:30:00Z"
}
```

### Business (Detalle - con objetos anidados)

```json
{
  "id": "biz_123",
  "name": "Taquería El Buen Sazón",
  "owner_id": "user_456",
  "location": {
    "lat": 19.4326,
    "lng": -99.1332
  },
  "avg_rating": 4.8,
  "categories": ["TACOS", "MEXICANA"],
  "products": [
    {
      "name": "Taco al pastor",
      "price": 2.5,
      "description": null
    },
    {
      "name": "Taco de suadero",
      "price": 2.5,
      "description": "Con queso y cebolla"
    }
  ],
  "reviews": [
    {
      "id": "rev_789",
      "business_id": "biz_123",
      "user_id": "user_101",
      "rating": 5,
      "comment": "Excelente sabor",
      "images": ["https://cdn.cimareviews.com/img1.jpg"],
      "created_at": "2025-01-20T18:45:00Z"
    }
  ]
}
```

### Business (Listado - solo IDs)

```json
{
  "id": "biz_123",
  "name": "Taquería El Buen Sazón",
  "owner_id": "user_456",
  "location": {
    "lat": 19.4326,
    "lng": -99.1332
  },
  "avg_rating": 4.8,
  "categories": ["TACOS", "MEXICANA"],
  "distance_km": 1.2
}
```

### Review

```json
{
  "id": "rev_789",
  "business_id": "biz_123",
  "user_id": "user_101",
  "rating": 5,
  "comment": "Excelente sabor",
  "images": ["https://cdn.cimareviews.com/img1.jpg"],
  "created_at": "2025-01-20T18:45:00Z"
}
```

### Report

```json
{
  "id": "rep_001",
  "reason": "Lenguaje ofensivo",
  "reporter_id": "user_456",
  "reported_user_id": "user_789",
  "business_id": null,
  "review_id": "rev_789",
  "status": "PENDING",
  "created_at": "2025-01-21T09:00:00Z"
}
```

### Event

```json
{
  "id": "evt_001",
  "title": "Noche de Tacos",
  "description": "Descuentos en todos los tacos",
  "date": "2025-02-14T20:00:00Z",
  "business_ids": ["biz_123", "biz_456"],
  "image_url": "https://cdn.cimareviews.com/event.jpg"
}
```

### Session (Respuesta de login)

```json
{
  "token": "eyJhbGciOiJIUzI1NiIs...",
  "user": {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "name": "Ana García",
    "email": "ana@example.com",
    "roles": ["CUSTOMER"],
    "created_at": "2025-01-15T10:30:00Z"
  },
  "expires_at": "2025-01-15T11:00:00Z"
}
```

### Product

```json
{
  "name": "Taco al pastor",
  "price": 2.5,
  "description": "Con piña y cilantro"
}
```

## Enumeraciones

### Role
```json
["ADMIN", "MODERATOR", "SELLER", "CUSTOMER"]
```

### Category
```json
["VEGANO", "CAFETERIA", "ASIATICA", "RAMEN", "MEXICANA", "DESAYUNOS", "PANADERIA", "SUSHI", "PIZZA", "HAMBURGUESAS", "TACOS", "ITALIANA", "ENSALADAS", "POSTRES"]
```

### Permission
```json
["DELETE_ANY_REVIEW", "CREATE_BUSINESS", "EDIT_ANY_BUSINESS", "DELETE_ANY_BUSINESS", "BAN_USER", "VIEW_ANALYTICS"]
```

### ReportStatus
```json
["PENDING", "REVIEWED", "RESOLVED", "REJECTED"]
```

## Endpoints y Ejemplos

### Autenticación (`/api/v1/auth`)

| Método | Endpoint | Descripción | Autenticación |
|--------|----------|-------------|---------------|
| POST | `/auth/register` | Registrar nuevo usuario | ❌ |
| POST | `/auth/login` | Iniciar sesión (JWT) | ❌ |
| POST | `/auth/logout` | Cerrar sesión | ✅ |
| POST | `/auth/refresh` | Refrescar token | ✅ |
| POST | `/auth/change-password` | Cambiar contraseña | ✅ |
| POST | `/auth/forgot-password` | Recuperar contraseña | ❌ |

#### POST /api/v1/auth/register

**Request**:
```json
{
  "name": "Ana García",
  "email": "ana@example.com",
  "password": "SecurePass123"
}
```

**Response** (201 Created):
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "name": "Ana García",
  "email": "ana@example.com",
  "roles": ["CUSTOMER"],
  "created_at": "2025-01-15T10:30:00Z"
}
```

#### POST /api/v1/auth/login

**Request**:
```json
{
  "email": "ana@example.com",
  "password": "SecurePass123"
}
```

**Response** (200 OK):
```json
{
  "token": "eyJhbGciOiJIUzI1NiIs...",
  "user": {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "name": "Ana García",
    "email": "ana@example.com",
    "roles": ["CUSTOMER"],
    "created_at": "2025-01-15T10:30:00Z"
  },
  "expires_at": "2025-01-15T11:00:00Z"
}
```

### Usuarios (`/api/v1/users`)

| Método | Endpoint | Descripción | Autenticación |
|--------|----------|-------------|---------------|
| GET | `/users/me` | Obtener perfil propio | ✅ |
| PUT | `/users/me` | Actualizar perfil propio | ✅ |
| GET | `/users/{user_id}` | Obtener perfil de otro usuario | ✅ |
| GET | `/users/{user_id}/reviews` | Reseñas de un usuario | ✅ |
| GET | `/users` | Listar usuarios (admin) | 🔒 Admin |

#### GET /api/v1/users/me

**Response** (200 OK):
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "name": "Ana García",
  "email": "ana@example.com",
  "roles": ["CUSTOMER"],
  "created_at": "2025-01-15T10:30:00Z"
}
```

### Negocios (`/api/v1/businesses`)

| Método | Endpoint | Descripción | Autenticación |
|--------|----------|-------------|---------------|
| GET | `/businesses` | Listar negocios (paginated) | ❌ |
| GET | `/businesses/nearby` | Negocios cercanos (geolocalización) | ❌ |
| GET | `/businesses/search` | Búsqueda por texto | ❌ |
| GET | `/businesses/{business_id}` | Detalle del negocio | ❌ |
| POST | `/businesses` | Crear negocio | ✅ |
| PUT | `/businesses/{business_id}` | Actualizar negocio | ✅ (owner/admin) |
| DELETE | `/businesses/{business_id}` | Eliminar negocio | ✅ (owner/admin) |
| GET | `/businesses/{business_id}/reviews` | Reseñas del negocio | ❌ |

#### POST /api/v1/businesses

**Request**:
```json
{
  "name": "Pizzeria Roma",
  "description": "Pizza artesanal italiana",
  "location": {
    "lat": 19.4326,
    "lng": -99.1332
  },
  "categories": ["PIZZA", "ITALIANA"],
  "phone": "+525555123456"
}
```

**Response** (201 Created):
```json
{
  "id": "biz_789",
  "name": "Pizzeria Roma",
  "owner_id": "user_456",
  "location": {
    "lat": 19.4326,
    "lng": -99.1332
  },
  "avg_rating": 0,
  "categories": ["PIZZA", "ITALIANA"],
  "products": [],
  "reviews": [],
  "created_at": "2025-01-22T12:00:00Z"
}
```

#### GET /api/v1/businesses/nearby?lat=19.4326&lng=-99.1332&radius=5

**Response** (200 OK - Listado con datos básicos):
```json
{
  "data": [
    {
      "id": "biz_123",
      "name": "Taquería El Buen Sazón",
      "owner_id": "user_456",
      "location": {
        "lat": 19.4326,
        "lng": -99.1332
      },
      "avg_rating": 4.8,
      "categories": ["TACOS", "MEXICANA"],
      "distance_km": 1.2
    }
  ],
  "total": 1,
  "page": 1,
  "limit": 20
}
```

#### GET /api/v1/businesses/{business_id}

**Response** (200 OK - Detalle con objetos anidados):
```json
{
  "id": "biz_123",
  "name": "Taquería El Buen Sazón",
  "owner_id": "user_456",
  "location": {
    "lat": 19.4326,
    "lng": -99.1332
  },
  "avg_rating": 4.8,
  "categories": ["TACOS", "MEXICANA"],
  "products": [
    {
      "name": "Taco al pastor",
      "price": 2.5,
      "description": null
    }
  ],
  "reviews": [
    {
      "id": "rev_789",
      "business_id": "biz_123",
      "user_id": "user_101",
      "rating": 5,
      "comment": "Excelente sabor",
      "images": ["https://cdn.cimareviews.com/img1.jpg"],
      "created_at": "2025-01-20T18:45:00Z"
    }
  ]
}
```

### Reseñas (`/api/v1/reviews`)

| Método | Endpoint | Descripción | Autenticación |
|--------|----------|-------------|---------------|
| POST | `/reviews` | Crear reseña | ✅ |
| PUT | `/reviews/{review_id}` | Editar reseña | ✅ (author/admin) |
| DELETE | `/reviews/{review_id}` | Eliminar reseña | ✅ (author/admin) |
| POST | `/reviews/{review_id}/report` | Reportar reseña | ✅ |

#### POST /api/v1/reviews

**Request**:
```json
{
  "business_id": "biz_123",
  "rating": 5,
  "comment": "¡Delicioso! Excelente servicio",
  "images": ["https://imgur.com/foto1.jpg", "https://imgur.com/foto2.jpg"]
}
```

**Response** (201 Created):
```json
{
  "id": "rev_999",
  "business_id": "biz_123",
  "user_id": "user_456",
  "rating": 5,
  "comment": "¡Delicioso! Excelente servicio",
  "images": ["https://imgur.com/foto1.jpg", "https://imgur.com/foto2.jpg"],
  "created_at": "2025-01-22T13:30:00Z"
}
```

### Reportes (`/api/v1/reports`)

| Método | Endpoint | Descripción | Autenticación |
|--------|----------|-------------|---------------|
| POST | `/reports` | Crear reporte | ✅ |
| GET | `/reports` | Listar reportes | 🔒 Moderator+ |
| PUT | `/reports/{report_id}` | Actualizar estado | 🔒 Moderator+ |
| GET | `/reports/pending` | Reportes pendientes | 🔒 Moderator+ |

#### POST /api/v1/reports

**Request**:
```json
{
  "reason": "Comentario ofensivo",
  "reported_user_id": "user_789",
  "review_id": "rev_789"
}
```

**Response** (201 Created):
```json
{
  "id": "rep_001",
  "reason": "Comentario ofensivo",
  "reporter_id": "user_456",
  "reported_user_id": "user_789",
  "business_id": null,
  "review_id": "rev_789",
  "status": "PENDING",
  "created_at": "2025-01-21T09:00:00Z"
}
```

### Eventos (`/api/v1/events`)

| Método | Endpoint | Descripción | Autenticación |
|--------|----------|-------------|---------------|
| GET | `/events` | Listar eventos | ❌ |
| GET | `/events/upcoming` | Próximos eventos | ❌ |
| GET | `/events/{event_id}` | Detalle del evento | ❌ |
| POST | `/events/{event_id}/register` | Registrar negocio | ✅ (owner) |

#### GET /api/v1/events/upcoming

**Response** (200 OK):
```json
{
  "data": [
    {
      "id": "evt_001",
      "title": "Noche de Tacos",
      "description": "Descuentos en todos los tacos",
      "date": "2025-02-14T20:00:00Z",
      "business_ids": ["biz_123", "biz_456"],
      "image_url": "https://cdn.cimareviews.com/event.jpg"
    }
  ],
  "total": 1,
  "page": 1,
  "limit": 20
}
```

## Ejemplos de Uso

### Registro e Inicio de Sesión

```bash
# Registrar usuario
curl -X POST "http://localhost:8000/api/v1/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Ana García",
    "email": "ana@example.com",
    "password": "SecurePass123"
  }'

# Iniciar sesión
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "ana@example.com",
    "password": "SecurePass123"
  }'
```

### Gestión de Negocios

```bash
# Obtener token JWT (guardar el token de la respuesta anterior)
TOKEN="eyJhbGciOiJIUzI1NiIs..."

# Crear negocio
curl -X POST "http://localhost:8000/api/v1/businesses" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{
    "name": "Pizzeria Roma",
    "description": "Pizza artesanal italiana",
    "location": {"lat": 19.4326, "lng": -99.1332},
    "categories": ["PIZZA", "ITALIANA"],
    "phone": "+525555123456"
  }'

# Listar negocios cercanos
curl -X GET "http://localhost:8000/api/v1/businesses/nearby?lat=19.4326&lng=-99.1332&radius=5"

# Buscar negocios
curl -X GET "http://localhost:8000/api/v1/businesses/search?q=pizza"
```

### Gestión de Reseñas

```bash
# Crear reseña
curl -X POST "http://localhost:8000/api/v1/reviews" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{
    "business_id": "biz_123",
    "rating": 5,
    "comment": "¡Excelente pizza! Muy recomendado",
    "images": ["https://example.com/foto1.jpg"]
  }'

# Obtener reseñas de un negocio
curl -X GET "http://localhost:8000/api/v1/reviews/business/biz_123"

# Actualizar reseña propia
curl -X PUT "http://localhost:8000/api/v1/reviews/rev_999" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{
    "rating": 4,
    "comment": "Buena pizza, pero el servicio podría mejorar"
  }'
```

### Gestión de Usuarios

```bash
# Obtener perfil propio
curl -X GET "http://localhost:8000/api/v1/users/me" \
  -H "Authorization: Bearer $TOKEN"

# Actualizar perfil
curl -X PUT "http://localhost:8000/api/v1/users/me" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{
    "name": "Ana García López"
  }'

# Ver perfil de otro usuario
curl -X GET "http://localhost:8000/api/v1/users/user_456" \
  -H "Authorization: Bearer $TOKEN"
```

### Gestión de Reportes (Moderadores)

```bash
# Crear reporte
curl -X POST "http://localhost:8000/api/v1/reports" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{
    "reason": "Comentario ofensivo",
    "reported_user_id": "user_789",
    "review_id": "rev_789"
  }'

# Listar reportes pendientes (solo moderadores)
curl -X GET "http://localhost:8000/api/v1/reports" \
  -H "Authorization: Bearer $TOKEN_MODERATOR"

# Resolver reporte
curl -X PUT "http://localhost:8000/api/v1/reports/rep_001" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN_MODERATOR" \
  -d '{
    "status": "RESOLVED",
    "notes": "Usuario advertido"
  }'
```

## Modelo ER BD

```mermaid
erDiagram
    User ||--o{ Business : owns
    User ||--o{ Review : writes
    User ||--o{ Report : creates
    User ||--o{ UserRole : has
    
    Business ||--o{ Review : receives
    Business ||--o{ BusinessCategory : has
    Business ||--o{ Product : offers
    Business ||--o{ EventBusiness : participates
    
    Review ||--o{ Report : can_be_reported
    Review ||--o{ ReviewImage : has
    
    Event ||--o{ EventBusiness : includes
    
    User {
        uuid id PK
        string email UK
        string name
        string hashed_password
        timestamp created_at
        timestamp updated_at
        timestamp last_login
        boolean is_active
        boolean is_banned
        text ban_reason
    }
    
    Role {
        string name PK
        text description
    }
    
    UserRole {
        uuid user_id FK
        string role_name FK
    }
    
    Business {
        uuid id PK
        string name
        string slug UK
        uuid owner_id FK
        geometry location
        string address
        string phone
        string email
        text description
        float avg_rating
        int review_count
        timestamp created_at
        timestamp updated_at
        boolean is_active
        boolean is_verified
        text social_links
    }
    
    Category {
        string name PK
        string icon
        string color
        int display_order
    }
    
    BusinessCategory {
        uuid business_id FK
        string category_name FK
    }
    
    Product {
        uuid id PK
        uuid business_id FK
        string name
        text description
        decimal price
        string image_url
        boolean is_available
        int display_order
    }
    
    Review {
        uuid id PK
        uuid business_id FK
        uuid user_id FK
        int rating
        text comment
        timestamp created_at
        timestamp updated_at
        boolean is_edited
        boolean is_deleted
    }
    
    ReviewImage {
        uuid id PK
        uuid review_id FK
        string image_url
        int display_order
        timestamp created_at
    }
    
    Report {
        uuid id PK
        string reason
        uuid reporter_id FK
        uuid reported_user_id FK
        uuid business_id FK
        uuid review_id FK
        string status
        text resolution
        uuid resolved_by FK
        timestamp created_at
        timestamp resolved_at
    }
    
    Event {
        uuid id PK
        string title
        string slug UK
        text description
        timestamp start_date
        timestamp end_date
        uuid created_by FK
        string image_url
        string banner_url
        string location_name
        geometry location
        boolean is_active
        timestamp created_at
    }
    
    EventBusiness {
        uuid event_id FK
        uuid business_id FK
        timestamp registered_at
        boolean is_confirmed
    }
    
    Session {
        uuid id PK
        uuid user_id FK
        string token UK
        string refresh_token
        timestamp expires_at
        timestamp created_at
        string ip_address
        text user_agent
        boolean is_revoked
    }
    
    Notification {
        uuid id PK
        uuid user_id FK
        string title
        text message
        string type
        jsonb data
        boolean is_read
        timestamp created_at
    }
    
    AuditLog {
        uuid id PK
        uuid user_id FK
        string action
        string entity_type
        uuid entity_id
        jsonb old_values
        jsonb new_values
        string ip_address
        timestamp created_at
    }
```

## Configuración con Docker

**`docker-compose.yml`**
```yaml
version: '3.8'

services:
  api:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql+asyncpg://cimareviews:password@postgres:5432/cimareviews_db
      - REDIS_URL=redis://redis:6379/0
    depends_on:
      - postgres
      - redis
    volumes:
      - ./app:/app
    command: uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

  postgres:
    image: postgis/postgis:14-3.4
    environment:
      - POSTGRES_USER=cimareviews
      - POSTGRES_PASSWORD=password
      - POSTGRES_DB=cimareviews_db
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data

  minio:
    image: minio/minio
    command: server /data --console-address ":9001"
    environment:
      - MINIO_ROOT_USER=minioadmin
      - MINIO_ROOT_PASSWORD=minioadmin
    ports:
      - "9000:9000"
      - "9001:9001"
    volumes:
      - minio_data:/data

volumes:
  postgres_data:
  redis_data:
  minio_data:
```

## Dependencias Principales

```txt
# requirements/base.txt

# Core
fastapi==0.109.0
uvicorn[standard]==0.27.0
python-dotenv==1.0.0

# Database
sqlalchemy==2.0.25
asyncpg==0.29.0
alembic==1.13.0
geoalchemy2==0.14.0

# Validation & Serialization
pydantic==2.5.3
pydantic-settings==2.1.0

# Authentication
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
python-multipart==0.0.6

# Caching & Queue
redis==5.0.1
celery==5.3.4

# File Storage
boto3==1.34.0
Pillow==10.2.0

# Email
fastapi-mail==1.4.1

# Geolocation
geopy==2.4.1

# Monitoring & Logging
prometheus-fastapi-instrumentator==6.1.0
loguru==0.7.2

# Utils
tenacity==8.2.3
python-dateutil==2.8.2
```

## Pruebas

### Ejecutar Tests

```bash
# Todos los tests
pytest

# Con cobertura
pytest --cov=app --cov-report=html

# Tests específicos
pytest tests/test_api/test_businesses.py

# Modo verbose
pytest -v
```

### Ejemplo de Test

**`tests/test_api/test_auth.py`**
```python
import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_register_user(client: AsyncClient):
    response = await client.post("/api/v1/auth/register", json={
        "name": "Test User",
        "email": "test@example.com",
        "password": "SecurePass123"
    })
    
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "test@example.com"
    assert data["name"] == "Test User"
    assert "id" in data
    assert "created_at" in data

@pytest.mark.asyncio
async def test_login_success(client: AsyncClient, test_user):
    response = await client.post("/api/v1/auth/login", json={
        "email": test_user.email,
        "password": "testpass123"
    })
    
    assert response.status_code == 200
    data = response.json()
    assert "token" in data
    assert "user" in data
    assert "expires_at" in data
```

## Desarrollo

### Configuración del Entorno

```bash
# Instalar dependencias de desarrollo
pip install -r requirements/dev.txt

# Configurar pre-commit hooks
pre-commit install

# Ejecutar linter y formateador
black app/
isort app/
flake8 app/
mypy app/
```

### Migraciones de Base de Datos

```bash
# Crear nueva migración
alembic revision --autogenerate -m "Descripción del cambio"

# Aplicar migraciones
alembic upgrade head

# Ver estado
alembic current
```

### Documentación de API

La documentación automática está disponible en:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`
- **OpenAPI Schema**: `http://localhost:8000/openapi.json`

### Variables de Entorno

**`.env`**
```env
# Base de datos
DATABASE_URL=sqlite:///cimareviews.db

# JWT
JWT_SECRET_KEY=your-secret-key-here
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=30
JWT_REFRESH_TOKEN_EXPIRE_DAYS=7

# Redis (opcional)
REDIS_URL=redis://localhost:6379/0

# AWS S3 (opcional)
AWS_ACCESS_KEY_ID=your-access-key
AWS_SECRET_ACCESS_KEY=your-secret-key
AWS_S3_BUCKET_NAME=cimareviews-uploads

# Email (opcional)
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your-email@gmail.com
SMTP_PASSWORD=your-app-password

# Geocoding (opcional)
GOOGLE_MAPS_API_KEY=your-api-key
```

## Contribución

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

### Guías de Código

- **Python**: PEP 8
- **Commits**: Conventional Commits
- **Tests**: >80% cobertura
- **Documentación**: Docstrings en inglés

## Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## Soporte

- 📧 **Email**: soporte@cimareviews.com
- 📖 **Documentación**: [docs.cimareviews.com](https://docs.cimareviews.com)
- 🐛 **Issues**: [GitHub Issues](https://github.com/cimareviews/api/issues)
- 💬 **Discord**: [CimaReviews Community](https://discord.gg/cimareviews)

---

**CimaReviews API** - Construyendo la mejor plataforma de reseñas alimenticias 🚀
```

## Despliegue

### Usando Docker Compose (Producción)

```yaml
# docker-compose.prod.yml
version: '3.8'

services:
  api:
    build:
      context: .
      dockerfile: docker/Dockerfile.prod
    environment:
      - ENVIRONMENT=production
      - DATABASE_URL=${DATABASE_URL}
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
    deploy:
      replicas: 3
      resources:
        limits:
          cpus: '1'
          memory: 1G

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
    depends_on:
      - api
```

### Usando Gunicorn con Uvicorn Workers

```bash
gunicorn app.main:app \
  --workers 4 \
  --worker-class uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000 \
  --timeout 120
```

## Documentación Interactiva

Una vez que el servidor esté corriendo:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`
- **OpenAPI JSON**: `http://localhost:8000/openapi.json`

## Monitoreo

### Endpoints de Health Check

```bash
# Health check básico
GET /health
# Response: {"status": "healthy", "version": "1.0.0"}

# Ready check (para K8s)
GET /ready
# Response: {"status": "ready"}

# Métricas Prometheus
GET /metrics
```


---

**Versión**: 1.0.0  
**Estado**: En desarrollo  
**Última actualización**: 2026-05-07

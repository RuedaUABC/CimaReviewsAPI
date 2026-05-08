# init-api.ps1
# Script de inicialización para CimaReviews API
# Ejecutar DENTRO de la carpeta del proyecto vacía

param(
    [switch]$UseDocker = $true,
    [switch]$SkipDependencies = $false
)

# Colores para output
$Green = "Green"
$Yellow = "Yellow"
$Red = "Red"
$Cyan = "Cyan"

function Write-Success {
    param([string]$Message)
    Write-Host "✓ $Message" -ForegroundColor $Green
}

function Write-Info {
    param([string]$Message)
    Write-Host "ℹ $Message" -ForegroundColor $Cyan
}

function Write-Warning {
    param([string]$Message)
    Write-Host "⚠ $Message" -ForegroundColor $Yellow
}

function Write-Error {
    param([string]$Message)
    Write-Host "✗ $Message" -ForegroundColor $Red
}

function Test-Command {
    param([string]$Command)
    $null -ne (Get-Command $Command -ErrorAction SilentlyContinue)
}

Clear-Host
Write-Host "========================================" -ForegroundColor $Green
Write-Host "  CimaReviews API - Inicialización" -ForegroundColor $Green
Write-Host "========================================" -ForegroundColor $Green
Write-Host ""

# Verificar requisitos
Write-Info "Verificando requisitos del sistema..."

if (-not (Test-Command "python")) {
    Write-Error "Python no encontrado. Instala Python 3.10+ desde https://www.python.org/downloads/"
    exit 1
}

if (-not (Test-Command "pip")) {
    Write-Error "pip no encontrado"
    exit 1
}

Write-Success "Python $(python --version)"
Write-Success "pip $(pip --version)"

if ($UseDocker) {
    if (Test-Command "docker") {
        Write-Success "Docker encontrado"
    } else {
        Write-Warning "Docker no encontrado - se usará modo local"
        $UseDocker = $false
    }
}

Write-Host ""
Write-Info "Creando estructura del proyecto en: $(Get-Location)"

# Crear estructura de carpetas
$directories = @(
    "app/api/v1",
    "app/api/deps",
    "app/core",
    "app/models",
    "app/schemas",
    "app/services",
    "app/repositories",
    "app/utils",
    "migrations/versions",
    "tests/test_api",
    "tests/test_services",
    "tests/test_repositories",
    "scripts",
    "docker",
    "requirements"
)

foreach ($dir in $directories) {
    New-Item -ItemType Directory -Path $dir -Force | Out-Null
    Write-Success "Creado: $dir"
}

# Crear archivos base
Write-Host ""
Write-Info "Creando archivos del proyecto..."

# app/__init__.py
@"
\"\"\"
CimaReviews API
\"\"\"
__version__ = "1.0.0"
"@ | Out-File -FilePath "app/__init__.py" -Encoding UTF8

# app/main.py
@"
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
import logging

from app.api.v1 import auth, users, businesses, reviews, reports, events
from app.core.config import settings

# Configurar logging
logging.basicConfig(
    level=settings.LOG_LEVEL,
    format=settings.LOG_FORMAT
)
logger = logging.getLogger(__name__)

# Crear app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="API para CimaReviews - Reseñas de negocios alimenticios",
    docs_url="/docs" if settings.DEBUG else None,
    redoc_url="/redoc" if settings.DEBUG else None,
)

# Middlewares
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=settings.ALLOWED_HOSTS,
)

# Health check
@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": settings.APP_VERSION}

@app.get("/ready")
async def readiness_check():
    return {"status": "ready"}

# Registrar routers
app.include_router(auth.router, prefix="/api/v1/auth", tags=["Authentication"])
app.include_router(users.router, prefix="/api/v1/users", tags=["Users"])
app.include_router(businesses.router, prefix="/api/v1/businesses", tags=["Businesses"])
app.include_router(reviews.router, prefix="/api/v1/reviews", tags=["Reviews"])
app.include_router(reports.router, prefix="/api/v1/reports", tags=["Reports"])
app.include_router(events.router, prefix="/api/v1/events", tags=["Events"])

@app.on_event("startup")
async def startup_event():
    logger.info(f"Starting {settings.APP_NAME} v{settings.APP_VERSION}")

@app.on_event("shutdown")
async def shutdown_event():
    logger.info("Shutting down application")
"@ | Out-File -FilePath "app/main.py" -Encoding UTF8

# app/config.py
@"
from typing import List, Optional
from pydantic_settings import BaseSettings
from pydantic import ConfigDict
import json

class Settings(BaseSettings):
    # App
    APP_NAME: str = "CimaReviews API"
    APP_VERSION: str = "1.0.0"
    ENVIRONMENT: str = "development"
    DEBUG: bool = True
    SECRET_KEY: str = "your-secret-key-change-this"
    
    # Database
    DATABASE_URL: str = "postgresql+asyncpg://user:password@localhost:5432/cimareviews_db"
    DATABASE_POOL_SIZE: int = 20
    DATABASE_MAX_OVERFLOW: int = 40
    
    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"
    REDIS_CACHE_TTL: int = 3600
    
    # JWT
    JWT_SECRET_KEY: str = "jwt-secret-change-this"
    JWT_ALGORITHM: str = "HS256"
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    JWT_REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    
    # Rate Limiting
    RATE_LIMIT_PER_MINUTE: int = 60
    RATE_LIMIT_PER_HOUR: int = 1000
    
    # CORS
    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:8000"]
    ALLOWED_HOSTS: List[str] = ["*"]
    
    # Logging
    LOG_LEVEL: str = "INFO"
    LOG_FORMAT: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    model_config = ConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True
    )
    
    @property
    def cors_origins_list(self) -> List[str]:
        return self.CORS_ORIGINS if isinstance(self.CORS_ORIGINS, list) else json.loads(self.CORS_ORIGINS)

settings = Settings()
"@ | Out-File -FilePath "app/config.py" -Encoding UTF8

# app/api/v1/__init__.py
@"
from app.api.v1 import auth, users, businesses, reviews, reports, events
"@ | Out-File -FilePath "app/api/v1/__init__.py" -Encoding UTF8

# app/api/v1/auth.py
@"
from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from datetime import timedelta

router = APIRouter()

@router.post("/register")
async def register():
    return {"message": "Register endpoint - por implementar"}

@router.post("/login")
async def login():
    return {"message": "Login endpoint - por implementar"}

@router.post("/logout")
async def logout():
    return {"message": "Logout endpoint - por implementar"}
"@ | Out-File -FilePath "app/api/v1/auth.py" -Encoding UTF8

# app/api/v1/users.py
@"
from fastapi import APIRouter

router = APIRouter()

@router.get("/me")
async def get_me():
    return {"message": "Get current user - por implementar"}

@router.put("/me")
async def update_me():
    return {"message": "Update current user - por implementar"}

@router.get("/{user_id}")
async def get_user(user_id: str):
    return {"message": f"Get user {user_id} - por implementar"}
"@ | Out-File -FilePath "app/api/v1/users.py" -Encoding UTF8

# app/api/v1/businesses.py
@"
from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def get_businesses():
    return {"message": "Get businesses - por implementar"}

@router.get("/nearby")
async def get_nearby_businesses():
    return {"message": "Get nearby businesses - por implementar"}

@router.get("/{business_id}")
async def get_business(business_id: str):
    return {"message": f"Get business {business_id} - por implementar"}

@router.post("/")
async def create_business():
    return {"message": "Create business - por implementar"}
"@ | Out-File -FilePath "app/api/v1/businesses.py" -Encoding UTF8

# app/api/v1/reviews.py
@"
from fastapi import APIRouter

router = APIRouter()

@router.post("/")
async def create_review():
    return {"message": "Create review - por implementar"}

@router.delete("/{review_id}")
async def delete_review(review_id: str):
    return {"message": f"Delete review {review_id} - por implementar"}
"@ | Out-File -FilePath "app/api/v1/reviews.py" -Encoding UTF8

# app/api/v1/reports.py
@"
from fastapi import APIRouter

router = APIRouter()

@router.post("/")
async def create_report():
    return {"message": "Create report - por implementar"}

@router.get("/")
async def get_reports():
    return {"message": "Get reports - por implementar"}
"@ | Out-File -FilePath "app/api/v1/reports.py" -Encoding UTF8

# app/api/v1/events.py
@"
from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def get_events():
    return {"message": "Get events - por implementar"}

@router.get("/{event_id}")
async def get_event(event_id: str):
    return {"message": f"Get event {event_id} - por implementar"}
"@ | Out-File -FilePath "app/api/v1/events.py" -Encoding UTF8

# requirements/base.txt
@"
# Core
fastapi==0.109.0
uvicorn[standard]==0.27.0
python-dotenv==1.0.0

# Database
sqlalchemy==2.0.25
asyncpg==0.29.0
alembic==1.13.0

# Validation
pydantic==2.5.3
pydantic-settings==2.1.0

# Authentication
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
python-multipart==0.0.6

# Utils
python-dateutil==2.8.2
"@ | Out-File -FilePath "requirements/base.txt" -Encoding UTF8

# .env.example
@"
# App
APP_NAME=CimaReviews API
APP_VERSION=1.0.0
ENVIRONMENT=development
DEBUG=True
SECRET_KEY=your-secret-key-change-this-please

# Database
DATABASE_URL=postgresql+asyncpg://postgres:password@localhost:5432/cimareviews_db

# JWT
JWT_SECRET_KEY=jwt-secret-key-change-this
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=30
JWT_REFRESH_TOKEN_EXPIRE_DAYS=7

# CORS
CORS_ORIGINS=["http://localhost:3000", "http://localhost:8000"]
"@ | Out-File -FilePath ".env.example" -Encoding UTF8

# .gitignore
@"
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
env/
ENV/
.venv

# IDE
.vscode/
.idea/
*.swp
*.swo

# Database
*.db
*.sqlite

# Environment
.env
.venv

# Logs
*.log
logs/

# Testing
.pytest_cache/
.coverage
htmlcov/

# Docker
*.pid

# OS
.DS_Store
Thumbs.db
"@ | Out-File -FilePath ".gitignore" -Encoding UTF8

# docker-compose.yml (opcional)
if ($UseDocker) {
@"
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
    image: postgres:14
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

volumes:
  postgres_data:
  redis_data:
"@ | Out-File -FilePath "docker-compose.yml" -Encoding UTF8
}

# Crear entorno virtual
if (-not $SkipDependencies) {
    Write-Host ""
    Write-Info "Creando entorno virtual..."
    python -m venv venv
    Write-Success "Entorno virtual creado"
    
    Write-Info "Activando entorno virtual..."
    & ".\venv\Scripts\Activate.ps1"
    
    Write-Info "Instalando dependencias..."
    pip install --upgrade pip
    pip install -r requirements/base.txt
    Write-Success "Dependencias instaladas"
}

# Inicializar git si es necesario
if (Test-Command "git") {
    Write-Host ""
    Write-Info "Inicializando repositorio git..."
    git init
    git add .
    git commit -m "Initial commit: CimaReviews API structure"
    Write-Success "Git inicializado"
}

# Mostrar resumen final
Write-Host ""
Write-Host "========================================" -ForegroundColor $Green
Write-Host "  ¡Inicialización completada!" -ForegroundColor $Green
Write-Host "========================================" -ForegroundColor $Green
Write-Host ""
Write-Host "Estructura creada en: $(Get-Location)" -ForegroundColor $Cyan
Write-Host ""
Write-Host "Próximos pasos:" -ForegroundColor $Yellow
Write-Host "  1. Activar entorno virtual: .\venv\Scripts\Activate.ps1"
Write-Host "  2. Copiar .env.example a .env y configurar variables"
Write-Host "  3. Ejecutar la API: uvicorn app.main:app --reload"
Write-Host "  4. Ver documentación: http://localhost:8000/docs"
Write-Host ""
if ($UseDocker) {
    Write-Host "Alternativa con Docker:" -ForegroundColor $Yellow
    Write-Host "  docker-compose up -d"
    Write-Host ""
}
Write-Host "¡Feliz coding! 🚀" -ForegroundColor $Green
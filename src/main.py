from fastapi import FastAPI
from src.config import settings

# --- Importación de Routers de Módulos de Negocio ---
# Los módulos se instalan como dependencias a través de Git (ver pyproject.toml).
# La importación asume que el paquete del módulo (nombre normalizado por pip)
# expone un router en una ruta predecible.
#
# Ejemplo: chaplin-poop-manager -> chaplin_poop_manager
from chaplin_poop_manager.infrastructure.entry_points.handler import router as chaplin_poop_manager_router

# --- Creación de la Aplicación FastAPI ---
app = FastAPI(
    title=settings.APP_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# --- Endpoint de Health Check ---
# Esencial para verificar que el monolito está vivo y respondiendo.
@app.get("/", tags=["Health Check"])
def health_check():
    """
    Endpoint raíz para comprobaciones de estado (health checks).
    """
    return {"status": "ok"}

# --- Montaje de Routers de Módulos ---
# Cada módulo de negocio se monta en la API principal con un prefijo de ruta
# y etiquetas para agrupar sus endpoints en la documentación de OpenAPI.

# Módulo: Chaplin Poop Manager
app.include_router(
    chaplin_poop_manager_router,
    prefix="/poop-management",
    tags=["Gestión de Excrementos de Chaplin"]
)

# --- INSTRUCCIÓN PARA AÑADIR NUEVOS MÓDULOS ---
# 1. Añade la dependencia del nuevo módulo en `pyproject.toml`.
# 2. Instala la dependencia con `pip install -e .`
# 3. Importa el router del nuevo módulo aquí arriba.
# 4. Monta el router usando `app.include_router()` como en el ejemplo anterior.
#    Asegúrate de usar un `prefix` único y `tags` descriptivos.

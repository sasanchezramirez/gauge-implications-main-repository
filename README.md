# API Gateway para Monolito Modular

Este repositorio es el componente central de una arquitectura de **Monolito Modular**. No contiene lógica de negocio por sí mismo; su único propósito es actuar como un ensamblador y punto de entrada para múltiples módulos de negocio que existen en sus propios repositorios Git.

## 🎯 Objetivo

El objetivo de este proyecto es proporcionar una capa de API unificada (un gateway) que integre diferentes dominios de negocio (módulos) de forma desacoplada. Esto permite que los equipos trabajen de forma autónoma en sus módulos mientras el despliegue y la exposición al exterior se gestionan de forma centralizada.

## 🏛️ Arquitectura General

La arquitectura se basa en los siguientes principios:

1.  **API Gateway Central (`este repositorio`):** Un proyecto FastAPI muy ligero.
    -   Gestiona las dependencias de los módulos.
    -   Configura y monta los `APIRouter` de cada módulo.
    -   Proporciona un `health check` global.
    -   Define la configuración base (variables de entorno, etc.).

2.  **Módulos de Negocio (repositorios Git externos):**
    -   Cada módulo es un proyecto Python instalable.
    -   Contiene su propia lógica de negocio, modelos, y endpoints (expuestos a través de un `APIRouter`).
    -   Se versionan y gestionan de forma independiente.

3.  **Gestión de Dependencias:**
    -   `pyproject.toml` es la única fuente de verdad.
    -   Los módulos de negocio se añaden como dependencias Git, permitiendo fijar versiones a través de commits, tags o branches.

![Diagrama de Arquitectura](https://i.imgur.com/rG4J4tM.png)

## 🚀 Guía de Inicio Rápido

Sigue estos pasos para levantar el entorno de desarrollo local.

1.  **Clonar el repositorio:**
    ```bash
    git clone <URL_DEL_REPOSITORIO>
    cd gauge-implications-main-repository
    ```

2.  **Crear y activar un entorno virtual:**
    ```bash
    python -m venv .venv
    source .venv/bin/activate
    ```
    *En Windows, usa: `.venv\Scripts\activate`*

3.  **Instalar dependencias:**
    El siguiente comando instala el proyecto en modo editable (`-e .`) junto con las dependencias de desarrollo (`[dev]`). Pip se encargará de clonar e instalar los módulos definidos en `pyproject.toml`.
    ```bash
    pip install -e ".[dev]"
    ```

4.  **Ejecutar el servidor local:**
    Uvicorn iniciará el servidor con recarga automática (`--reload`), ideal para el desarrollo.
    ```bash
    uvicorn src.main:app --reload
    ```
    La API estará disponible en `http://127.0.0.1:8000`.
    La documentación interactiva (Swagger UI) se encontrará en `http://127.0.0.1:8000/docs`.

5.  **Ejecutar los tests:**
    Para verificar que todo está correctamente integrado, ejecuta los tests E2E.
    ```bash
    pytest
    ```

## 📦 Gestión de Dependencias

Todas las dependencias del proyecto se gestionan en el archivo `pyproject.toml`.

-   **Dependencias base:** Librerías como `fastapi` o `pydantic-settings` se listan en la sección `[project.dependencies]`.
-   **Módulos de negocio:** Se añaden como dependencias Git, usando la sintaxis `nombre-del-paquete @ git+https://...`. Esto le indica a `pip` que clone el repositorio e instale el paquete.
-   **Dependencias de desarrollo:** Herramientas como `pytest` se encuentran en `[project.optional-dependencies]`, bajo la clave `dev`.

## ✨ Cómo Añadir un Nuevo Módulo de Negocio

Este es el flujo de trabajo principal para extender la funcionalidad del monolito.

**Paso 1: Añadir la dependencia en `pyproject.toml`**

Abre el archivo `pyproject.toml` y añade una nueva línea en la sección `[project.dependencies]` para tu módulo. Usa un commit, tag o branch específico para controlar la versión.

```toml
# pyproject.toml

[project]
...
dependencies = [
    "fastapi>=0.100.0",
    "uvicorn[standard]>=0.23.0",
    "pydantic-settings>=2.0.0",
    # Módulos existentes
    "chaplin-poop-manager @ git+https://github.com/example/chaplin-poop-manager.git#egg=chaplin-poop-manager",
    # ¡Añade tu nuevo módulo aquí!
    "nuevo-modulo-negocio @ git+https://github.com/tu-org/nuevo-modulo-negocio.git#egg=nuevo-modulo-negocio",
]
...
```

**Paso 2: Instalar el nuevo módulo**

Actualiza tu entorno local para que incluya el nuevo paquete:

```bash
pip install -e ".[dev]"
```

**Paso 3: Montar el router en `src/main.py`**

Edita `src/main.py` para importar y montar el `APIRouter` de tu nuevo módulo.

```python
# src/main.py

# ... (importaciones existentes)

# 1. Importa el router de tu nuevo módulo
from nuevo_modulo_negocio.infrastructure.api.router import router as nuevo_modulo_router

# ... (código de la app FastAPI)

# 2. Monta el nuevo router con un prefijo y tags descriptivos
app.include_router(
    nuevo_modulo_router,
    prefix="/nuevo-modulo",
    tags=["Nuevo Módulo de Negocio"]
)
```
**Nota:** La ruta de importación (`nuevo_modulo_negocio.infrastructure.api.router`) depende de la estructura interna de tu módulo. Asegúrate de que sea la correcta.

**Paso 4: Añadir un test E2E (Recomendado)**

Crea un nuevo archivo de test en `tests/e2e/`, por ejemplo `test_nuevo_modulo.py`, para verificar que al menos un endpoint de tu nuevo módulo responde correctamente. Esto asegura que la integración fue exitosa.

**Paso 5: Verificar**

Inicia el servidor (`uvicorn src.main:app --reload`) y navega a la documentación (`/docs`) para ver los nuevos endpoints bajo la etiqueta "Nuevo Módulo de Negocio". Ejecuta `pytest` para confirmar que todos los tests pasan.

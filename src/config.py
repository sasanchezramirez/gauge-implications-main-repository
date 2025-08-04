from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    """
    Gestiona las variables de entorno de la aplicación.
    Carga automáticamente las variables desde un archivo .env si existe.
    """
    APP_NAME: str = "API Monolito Modular"
    API_V1_STR: str = "/api/v1"

    # Configuraciones adicionales de Pydantic
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding='utf-8')

# Instancia única de la configuración para ser importada en otros módulos
settings = Settings()

"""
Application configuration using Pydantic Settings
"""
from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    # Server Configuration
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    DEBUG: bool = True

    # API Configuration
    API_V1_PREFIX: str = "/api/v1"
    PROJECT_NAME: str = "BioAlign-Sys"
    VERSION: str = "1.0.0"
    DESCRIPTION: str = "Sistema integral de análisis evolutivo y genómica comparativa"

    # CORS Configuration
    CORS_ORIGINS: str = "http://localhost:5173,http://localhost:3000"

    @property
    def cors_origins_list(self) -> List[str]:
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",")]

    # Database (for Phase 4)
    DATABASE_URL: str = "postgresql://bioalign:bioalign123@localhost:5432/bioalign_db"

    # NCBI Configuration (for Phase 4)
    NCBI_API_KEY: str = ""
    NCBI_EMAIL: str = ""

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()

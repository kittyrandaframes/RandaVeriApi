"""
Configuration management for RandaFrame API
"""
from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""
    
    # NIN API Configuration
    nin_api_base_url: str = "http://premiere.vuvaa.com/demo/NIN_Validation/nin_processor"
    encryption_key: str = "FD!-F=15B46BAD21"
    encryption_iv: str = "0123456789012345"
    enterprise_id: str = "Fgwzi7hZtWU"
    
    # RandaFrame API Configuration
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    debug: bool = True
    
    # CORS Configuration
    allowed_origins: str = "http://localhost:3000,http://localhost:5174,http://127.0.0.1:3000,http://127.0.0.1:5174"
    
    @property
    def cors_origins(self) -> List[str]:
        """Parse CORS origins from comma-separated string"""
        return [origin.strip() for origin in self.allowed_origins.split(",")]
    
    class Config:
        env_file = ".env"
        case_sensitive = False


# Global settings instance
settings = Settings()

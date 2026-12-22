from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "WIFI DE"
    database_url: str = "sqlite:///./wifi_de.db"
    app_secret: str = "change-this-to-a-long-random-secret"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()

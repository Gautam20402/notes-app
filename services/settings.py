from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    db_link: str
    secretkey: str
    algorithm: str
    expiretime: int
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()



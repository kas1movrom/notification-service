import pydantic_settings


class Settings(pydantic_settings.BaseSettings):
    smtp_host: str
    smtp_port: int = 587
    smtp_user: str
    smtp_password: str
    from_email: str
    debug_mode: bool = False
    redis_host: str = "localhost"
    redis_port: int = 6379
    redis_db: int

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()

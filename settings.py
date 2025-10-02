from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    OPENSEARCH_HOST: str
    OPENSEARCH_PORT: int
    OPENSEARCH_USER: str
    OPENSEARCH_INITIAL_ADMIN_PASSWORD: str
    FLUENT_PASSWD: str

    class Config:
        env_file = ".env"


settings = Settings()

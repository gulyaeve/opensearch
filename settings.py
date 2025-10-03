from typing import Optional
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    OPENSEARCH_HOST: str
    OPENSEARCH_API_PREFIX: Optional[str] = None
    OPENSEARCH_PORT: int
    OPENSEARCH_USER: str
    OPENSEARCH_INITIAL_ADMIN_PASSWORD: str
    FLUENT_PASSWD: str

    class Config:
        env_file = ".env"

    @property
    def opensearch_url(self) -> str:
        auth = f"{self.OPENSEARCH_USER}:{self.OPENSEARCH_INITIAL_ADMIN_PASSWORD}"
        if self.OPENSEARCH_API_PREFIX:
            url = f"{self.OPENSEARCH_HOST}:{self.OPENSEARCH_PORT}{self.OPENSEARCH_API_PREFIX}"
        else:
            url = f"{self.OPENSEARCH_HOST}:{self.OPENSEARCH_PORT}"
        return f"{auth}@{url}"


settings = Settings()

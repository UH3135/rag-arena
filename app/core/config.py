from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # App
    app_name: str = "better-rag"
    debug: bool = False

    # Neo4j
    neo4j_uri: str = "bolt://neo4j:7687"
    neo4j_username: str = "neo4j"
    neo4j_password: str = "password"

    # Qdrant
    qdrant_host: str = "qdrant"
    qdrant_port: int = 6333

    # Redis
    redis_host: str = "redis"
    redis_port: int = 6379

    # Google AI
    google_api_key: str = ""

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()

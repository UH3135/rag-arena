from langchain_neo4j import Neo4jGraph
from loguru import logger

from app.core.config import settings


def get_graph() -> Neo4jGraph:
    logger.info("Connecting to Neo4j at %s", settings.neo4j_uri)
    return Neo4jGraph(
        url=settings.neo4j_uri,
        username=settings.neo4j_username,
        password=settings.neo4j_password,
    )

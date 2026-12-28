from enum import Enum

class VectorDBEnums(Enum):
    """
    Enum class for VectorDB providers.
    """
    PINECONE = "pinecone"
    WEAVIATE = "weaviate"
    MILVUS = "milvus"
    QDRANT = "qdrant"
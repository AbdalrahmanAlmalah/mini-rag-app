from abc import ABC, abstractmethod

class VectorDBInterface(ABC):

    @abstractmethod
    def connect(self):
        """
        Connect to the vector database.
        """
        pass

    @abstractmethod    
    def disconnect(self):
        """
        Disconnect from the vector database.
        """
        pass

    @abstractmethod
    def is_collection_existed(self,collection_name: str) -> bool:
        """
        Check if the collection to the vector database exists.
        Returns:
            bool: True if the collection exists, False otherwise.
        """
        pass    

    @abstractmethod
    def list_all_collections(self) -> list:
        """
        List all collections in the vector database.
        Returns:
            list: A list of collection names.
        """
        pass

    @abstractmethod
    def get_collection_info(self, collection_name: str) -> dict:
        """
        Get information about a specific collection in the vector database.
        Args:
            collection_name (str): The name of the collection.  """
        pass
    @abstractmethod
    def delete_collection(self, collection_name: str) -> bool:
        """
        Delete a specific collection from the vector database.
        Args:
            collection_name (str): The name of the collection to delete. """
        pass
    @abstractmethod
    def create_collection(self, collection_name: str, embedding_size: int, do_rest: bool = False):
        """
        Create a new collection in the vector database.
        Args:
            collection_name (str): The name of the new collection.
            dimension (int): The dimensionality of the vectors in the collection.
            metric_type (str): The metric type for similarity search (e.g., "cosine", "euclidean").
        Returns:
            bool: True if the collection was created successfully, False otherwise.
        """
        pass


    @abstractmethod
    def insert_one(self, collection_name: str, text: str, vector: list, metadata: dict = None, record_id: str = None):
        """
        Insert a single vector into a collection in the vector database.
        Args:
            collection_name (str): The name of the collection to insert into.
            text (str): The text associated with the vector.
            vector (list): The vector to insert.
            metadata (dict, optional): Additional metadata associated with the vector. Defaults to None.
            record_id (str, optional): An optional record ID for the inserted vector. Defaults to None.
            """
        pass

    @abstractmethod
    def insert_many(self, collection_name: str, text: str, vector: list, metadata: dict = None, record_id: str = None,batch_size: int = 50):
        """
        Insert multiple vectors into a collection in the vector database.
        Args:
            collection_name (str): The name of the collection to insert into.
            text (str): The text associated with the vector.
            vector (list): The vector to insert.
            metadata (dict, optional): Additional metadata associated with the vector. Defaults to None.
            record_id (str, optional): An optional record ID for the inserted vector. Defaults to None.
            batch_size (int, optional): The number of vectors to insert in each batch. Defaults to 50.
                """
        pass

    @abstractmethod
    def search_by_vector(self, collection_name: str, vector: list, limit: int):
        """
        Search for similar vectors in a collection based on a given vector.
        Args:
            collection_name (str): The name of the collection to search in.
            vector (list): The query vector for similarity search.
            limit (int): The maximum number of results to return.
        Returns:
            list: A list of search results, each containing the matched vector and associated metadata.
        """
        pass
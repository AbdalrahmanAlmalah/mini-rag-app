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
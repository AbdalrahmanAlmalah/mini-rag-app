from abc import ABC, abstractmethod

class LLMINterface(ABC):


    @abstractmethod
    def set_generation_model(self, model_id: str):
        pass

    @abstractmethod
    def set_embedding_model(self, model_id: str, embedding_size: int ):
        pass 

        # when the temperature is set to 0, the model will always return the same output for the same input 
        # and when it is set to 1, the model will return more diverse outputs for the same input
        # so it is a number between 0 and 1 that controls the randomness of the output
    @abstractmethod
    def generate_text(self, prompt: str, chat_history: list = [], max_output_tokens: int=None , temperature: float =None):

        pass

        # to make the different between user query and the document type,
        #  we can use the document_type parameter to specify the type of document we are embedding.
        # to improve our victorization
    @abstractmethod
    def embed_text(self, text: str,document_type: str = None):
        pass

    @abstractmethod
    def consruct_prompt(self, prompt: str, role: str):
        pass

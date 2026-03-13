from abc import ABC, abstractmethod

class BaseParser(ABC):
    
    @abstractmethod
    def extract(self, file_path: str) -> str:
        pass

    
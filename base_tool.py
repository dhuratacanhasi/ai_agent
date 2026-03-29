from abc import ABC, abstractmethod
from typing import Dict, Any

class BaseTool(ABC):
    name: str
    description: str

    @abstractmethod
    def execute(self, args: Dict[str, Any]) -> str:
        pass

    @abstractmethod
    def get_declaration(self) -> Dict[str, Any]:
        pass
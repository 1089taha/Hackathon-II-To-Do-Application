from abc import ABC, abstractmethod
from typing import List, Optional
from uuid import UUID
from src.domain.models import Todo

class ITodoRepository(ABC):
    """
    Defines the storage contract for Todo entities.
    """
    @abstractmethod
    def add(self, todo: Todo) -> None:
        """Add a new todo to storage."""
        pass

    @abstractmethod
    def get_by_id(self, todo_id: UUID) -> Optional[Todo]:
        """Retrieve a todo by its unique ID."""
        pass

    @abstractmethod
    def get_all(self) -> List[Todo]:
        """Retrieve all todos from storage."""
        pass

    @abstractmethod
    def update(self, todo: Todo) -> None:
        """Update an existing todo in storage."""
        pass

    @abstractmethod
    def delete(self, todo_id: UUID) -> None:
        """Remove a todo from storage by its ID."""
        pass

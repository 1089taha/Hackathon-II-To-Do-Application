from abc import ABC, abstractmethod
from typing import List, Optional
from uuid import UUID
from src.domain.models import Todo

from src.repository.base import ITodoRepository
from src.domain.exceptions import ValidationError, TodoNotFoundError

class ITodoService(ABC):
    """
    Defines the business logic contract used by the CLI layer.
    """
    @abstractmethod
    def create_todo(self, title: str, description: Optional[str] = None) -> Todo:
        """Create a new todo task."""
        pass

    @abstractmethod
    def list_todos(self) -> List[Todo]:
        """List all todo tasks."""
        pass

    @abstractmethod
    def toggle_todo(self, todo_id: UUID) -> Todo:
        """Toggle the completion status of a todo."""
        pass

    @abstractmethod
    def update_todo(
        self,
        todo_id: UUID,
        title: Optional[str] = None,
        description: Optional[str] = None
    ) -> Todo:
        """Update title or description of a todo."""
        pass

    @abstractmethod
    def delete_todo(self, todo_id: UUID) -> None:
        """Delete a todo task."""
        pass

class TodoService(ITodoService):
    """
    Implementation of the Todo business logic.
    """
    def __init__(self, repository: ITodoRepository) -> None:
        self._repository = repository

    def _validate_todo(self, title: str, description: Optional[str]) -> None:
        if not title or not title.strip():
            raise ValidationError("Title cannot be empty")
        if len(title) > 200:
            raise ValidationError("Title must be 1-200 characters")
        if description and len(description) > 1000:
            raise ValidationError("Description must not exceed 1000 characters")

    def create_todo(self, title: str, description: Optional[str] = None) -> Todo:
        self._validate_todo(title, description)
        todo = Todo(title=title.strip(), description=description)
        self._repository.add(todo)
        return todo

    def list_todos(self) -> List[Todo]:
        return self._repository.get_all()

    def toggle_todo(self, todo_id: UUID) -> Todo:
        todo = self._repository.get_by_id(todo_id)
        if not todo:
            raise TodoNotFoundError(f"Todo with ID {todo_id} not found")
        todo.completed = not todo.completed
        self._repository.update(todo)
        return todo

    def update_todo(
        self,
        todo_id: UUID,
        title: Optional[str] = None,
        description: Optional[str] = None
    ) -> Todo:
        todo = self._repository.get_by_id(todo_id)
        if not todo:
            raise TodoNotFoundError(f"Todo with ID {todo_id} not found")

        new_title = title if title is not None else todo.title
        new_desc = description if description is not None else todo.description
        self._validate_todo(new_title, new_desc)

        if title is not None:
            todo.title = title.strip()
        if description is not None:
            todo.description = description
        self._repository.update(todo)
        return todo

    def delete_todo(self, todo_id: UUID) -> None:
        todo = self._repository.get_by_id(todo_id)
        if not todo:
            raise TodoNotFoundError(f"Todo with ID {todo_id} not found")
        self._repository.delete(todo_id)

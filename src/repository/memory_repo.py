from typing import List, Optional, Dict
from uuid import UUID
from src.domain.models import Todo
from src.repository.base import ITodoRepository

class MemoryTodoRepository(ITodoRepository):
    """
    In-memory implementation of the Todo repository using a dictionary.
    """
    def __init__(self) -> None:
        self._todos: Dict[UUID, Todo] = {}

    def add(self, todo: Todo) -> None:
        self._todos[todo.id] = todo

    def get_by_id(self, todo_id: UUID) -> Optional[Todo]:
        return self._todos.get(todo_id)

    def get_all(self) -> List[Todo]:
        # Return sorted by creation date
        return sorted(self._todos.values(), key=lambda x: x.created_at)

    def update(self, todo: Todo) -> None:
        if todo.id in self._todos:
            self._todos[todo.id] = todo

    def delete(self, todo_id: UUID) -> None:
        if todo_id in self._todos:
            del self._todos[todo_id]

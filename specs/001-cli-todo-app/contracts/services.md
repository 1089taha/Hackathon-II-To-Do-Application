# Service contracts: 001-cli-todo-app

## ITodoRepository (Interface)
Defines the storage contract.

```python
class ITodoRepository(ABC):
    @abstractmethod
    def add(self, todo: Todo) -> None: ...

    @abstractmethod
    def get_by_id(self, todo_id: UUID) -> Optional[Todo]: ...

    @abstractmethod
    def get_all(self) -> List[Todo]: ...

    @abstractmethod
    def update(self, todo: Todo) -> None: ...

    @abstractmethod
    def delete(self, todo_id: UUID) -> None: ...
```

## ITodoService (Interface)
Defines the business logic contract used by the CLI.

```python
class ITodoService(ABC):
    @abstractmethod
    def create_todo(self, title: str, description: Optional[str] = None) -> Todo: ...

    @abstractmethod
    def list_todos(self) -> List[Todo]: ...

    @abstractmethod
    def toggle_todo(self, todo_id: UUID) -> Todo: ...

    @abstractmethod
    def update_todo(self, todo_id: UUID, title: Optional[str], description: Optional[str]) -> Todo: ...

    @abstractmethod
    def delete_todo(self, todo_id: UUID) -> None: ...
```

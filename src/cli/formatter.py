from rich.console import Console
from rich.table import Table
from src.domain.models import Todo
from typing import List

class TodoFormatter:
    """
    Handles stylized terminal output using rich.
    """
    def __init__(self) -> None:
        self.console = Console()

    def display_list(self, todos: List[Todo]) -> None:
        if not todos:
            self.console.print("[yellow]Your todo list is empty. ●[/yellow]")
            return

        table = Table(title="Todo List", show_header=True, header_style="bold cyan")
        table.add_column("ID", style="dim", width=38)
        table.add_column("Status", width=10, justify="center")
        table.add_column("Title", style="bold")
        table.add_column("Description")

        for todo in todos:
            status_icon = "[green]✓[/green]" if todo.completed else "[yellow]●[/yellow]"
            status_text = "[green]Done[/green]" if todo.completed else "[yellow]Pending[/yellow]"

            table.add_row(
                str(todo.id),
                f"{status_icon} {status_text}",
                todo.title,
                todo.description or ""
            )

        self.console.print(table)

    def display_message(self, message: str, style: str = "green") -> None:
        self.console.print(f"[{style}]{message}[/{style}]")

    def display_error(self, message: str) -> None:
        self.console.print(f"[bold red]Error: {message} ✗[/bold red]")

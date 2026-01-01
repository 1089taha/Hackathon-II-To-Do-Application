import argparse
import sys
from uuid import UUID
from typing import Optional
from src.repository.memory_repo import MemoryTodoRepository
from src.application.services import TodoService
from src.cli.formatter import TodoFormatter
from src.domain.exceptions import ValidationError, TodoNotFoundError

class TodoCLI:
    """
    Main CLI application class following the 4-layer architecture.
    """
    def __init__(self) -> None:
        # In Phase I, persistence is in-memory only.
        # This instance will be fresh on every process start.
        # (Limitations of stateless in-memory persistence in CLI mode)
        self.service = TodoService(MemoryTodoRepository())
        self.formatter = TodoFormatter()

    def run(self) -> None:
        parser = argparse.ArgumentParser(description="Evolution of Todo - CLI")
        subparsers = parser.add_subparsers(dest="command", help="Available commands")

        # Add command
        add_parser = subparsers.add_parser("add", help="Add a new todo")
        add_parser.add_argument("title", help="Todo title")
        add_parser.add_argument("--desc", help="Optional description")

        # List command
        subparsers.add_parser("list", help="List all todos")

        # Toggle command
        toggle_parser = subparsers.add_parser("toggle", help="Toggle todo status")
        toggle_parser.add_argument("id", help="Todo UUID")

        # Update command
        update_parser = subparsers.add_parser("update", help="Update a todo")
        update_parser.add_argument("id", help="Todo UUID")
        update_parser.add_argument("--title", help="New title")
        update_parser.add_argument("--desc", help="New description")

        # Delete command
        delete_parser = subparsers.add_parser("delete", help="Delete a todo")
        delete_parser.add_argument("id", help="Todo UUID")

        # Interactive command
        subparsers.add_parser("interactive", help="Enter interactive REPL mode")

        args = parser.parse_args()

        try:
            if args.command == "add":
                todo = self.service.create_todo(args.title, args.desc)
                self.formatter.display_message(f"✓ Task added successfully: {todo.title} ({todo.id})")

            elif args.command == "list":
                todos = self.service.list_todos()
                self.formatter.display_list(todos)

            elif args.command == "toggle":
                try:
                    todo_id = UUID(args.id)
                    todo = self.service.toggle_todo(todo_id)
                    status = "complete ✓" if todo.completed else "pending ●"
                    self.formatter.display_message(f"Task marked as {status}")
                except ValueError:
                    self.formatter.display_error("Invalid UUID format")

            elif args.command == "update":
                try:
                    todo_id = UUID(args.id)
                    self.service.update_todo(todo_id, args.title, args.desc)
                    self.formatter.display_message("✓ Task updated successfully")
                except ValueError:
                    self.formatter.display_error("Invalid UUID format")

            elif args.command == "delete":
                try:
                    todo_id = UUID(args.id)
                    self.service.delete_todo(todo_id)
                    self.formatter.display_message("✓ Task deleted successfully")
                except ValueError:
                    self.formatter.display_error("Invalid UUID format")

            elif args.command == "interactive":
                # Import here to avoid circular dependencies
                from src.cli.interactive import InteractiveSession
                session = InteractiveSession(self.service, self.formatter)
                session.run()

            else:
                parser.print_help()

        except (ValidationError, TodoNotFoundError) as e:
            self.formatter.display_error(str(e))
        except Exception as e:
            self.formatter.display_error(f"An unexpected error occurred: {e}")
            sys.exit(1)

if __name__ == "__main__":
    cli = TodoCLI()
    cli.run()

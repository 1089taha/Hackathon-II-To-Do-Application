"""
Interactive REPL-style session for managing todos.

This module provides an InteractiveSession class that allows users to
perform multiple todo operations within a single runtime session.
"""

import shlex
from uuid import UUID
from typing import Optional, List
from src.application.services import ITodoService
from src.cli.formatter import TodoFormatter
from src.domain.exceptions import ValidationError, TodoNotFoundError


class InteractiveSession:
    """
    REPL-style interactive session for todo management.

    Provides a command-line interface where users can execute multiple
    todo operations (add, list, update, toggle, delete) without exiting
    and restarting the application.
    """

    def __init__(self, service: ITodoService, formatter: TodoFormatter) -> None:
        """
        Initialize the interactive session.

        Args:
            service: The todo service for business logic operations
            formatter: The formatter for displaying output
        """
        self.service = service
        self.formatter = formatter
        self.running = False

    def run(self) -> None:
        """
        Start the interactive REPL loop.

        Displays welcome message, processes commands in a loop, and
        handles graceful exit.
        """
        self.running = True
        self._display_welcome()

        while self.running:
            try:
                command_line = input("todo> ").strip()

                # Handle empty input
                if not command_line:
                    continue

                # Parse command and arguments
                try:
                    parts = shlex.split(command_line)
                except ValueError as e:
                    self.formatter.display_error(f"Invalid command syntax: {e}")
                    continue

                if not parts:
                    continue

                command = parts[0].lower()
                args = parts[1:]

                # Dispatch command
                self._dispatch_command(command, args)

            except KeyboardInterrupt:
                # Handle Ctrl+C gracefully
                self.formatter.display_message("\nUse 'exit' or 'quit' to leave.", "yellow")
                continue
            except EOFError:
                # Handle Ctrl+D gracefully
                self._exit_session()
                break

        self._display_goodbye()

    def _display_welcome(self) -> None:
        """Display welcome message and basic instructions."""
        self.formatter.console.print("\n[bold cyan]Welcome to Todo Interactive Mode![/bold cyan]")
        self.formatter.console.print("Type [bold]'help'[/bold] for available commands or [bold]'exit'[/bold] to quit.\n")

    def _display_goodbye(self) -> None:
        """Display goodbye message."""
        self.formatter.display_message("\nGoodbye! 👋", "cyan")

    def _dispatch_command(self, command: str, args: List[str]) -> None:
        """
        Dispatch command to appropriate handler.

        Args:
            command: The command to execute
            args: List of arguments for the command
        """
        command_handlers = {
            "add": self._handle_add,
            "list": self._handle_list,
            "update": self._handle_update,
            "toggle": self._handle_toggle,
            "delete": self._handle_delete,
            "help": self._handle_help,
            "exit": self._handle_exit,
            "quit": self._handle_exit,
        }

        handler = command_handlers.get(command)
        if handler:
            try:
                handler(args)
            except (ValidationError, TodoNotFoundError) as e:
                self.formatter.display_error(str(e))
            except Exception as e:
                self.formatter.display_error(f"An unexpected error occurred: {e}")
        else:
            self.formatter.display_error(f"Unknown command: '{command}'. Type 'help' for available commands.")

    def _handle_add(self, args: List[str]) -> None:
        """
        Handle 'add' command to create a new todo.

        Args:
            args: [title, --desc description]
        """
        if not args:
            self.formatter.display_error("Usage: add <title> [--desc <description>]")
            return

        title = args[0]
        description: Optional[str] = None

        # Parse optional --desc flag
        if len(args) >= 3 and args[1] == "--desc":
            description = args[2]
        elif len(args) >= 2 and args[1].startswith("--desc="):
            description = args[1].split("=", 1)[1]

        todo = self.service.create_todo(title, description)
        self.formatter.display_message(f"✓ Task added successfully: {todo.title} ({todo.id})")

    def _handle_list(self, args: List[str]) -> None:
        """
        Handle 'list' command to display all todos.

        Args:
            args: No arguments expected
        """
        todos = self.service.list_todos()
        self.formatter.display_list(todos)

    def _handle_update(self, args: List[str]) -> None:
        """
        Handle 'update' command to modify an existing todo.

        Args:
            args: <id> [--title <new_title>] [--desc <new_description>]
        """
        if not args:
            self.formatter.display_error("Usage: update <id> [--title <new_title>] [--desc <new_description>]")
            return

        try:
            todo_id = UUID(args[0])
        except ValueError:
            self.formatter.display_error("Invalid UUID format")
            return

        title: Optional[str] = None
        description: Optional[str] = None

        # Parse optional flags
        i = 1
        while i < len(args):
            if args[i] == "--title" and i + 1 < len(args):
                title = args[i + 1]
                i += 2
            elif args[i] == "--desc" and i + 1 < len(args):
                description = args[i + 1]
                i += 2
            elif args[i].startswith("--title="):
                title = args[i].split("=", 1)[1]
                i += 1
            elif args[i].startswith("--desc="):
                description = args[i].split("=", 1)[1]
                i += 1
            else:
                i += 1

        if title is None and description is None:
            self.formatter.display_error("At least one of --title or --desc must be provided")
            return

        self.service.update_todo(todo_id, title, description)
        self.formatter.display_message("✓ Task updated successfully")

    def _handle_toggle(self, args: List[str]) -> None:
        """
        Handle 'toggle' command to change completion status.

        Args:
            args: <id>
        """
        if not args:
            self.formatter.display_error("Usage: toggle <id>")
            return

        try:
            todo_id = UUID(args[0])
        except ValueError:
            self.formatter.display_error("Invalid UUID format")
            return

        todo = self.service.toggle_todo(todo_id)
        status = "complete ✓" if todo.completed else "pending ●"
        self.formatter.display_message(f"Task marked as {status}")

    def _handle_delete(self, args: List[str]) -> None:
        """
        Handle 'delete' command to remove a todo.

        Args:
            args: <id>
        """
        if not args:
            self.formatter.display_error("Usage: delete <id>")
            return

        try:
            todo_id = UUID(args[0])
        except ValueError:
            self.formatter.display_error("Invalid UUID format")
            return

        self.service.delete_todo(todo_id)
        self.formatter.display_message("✓ Task deleted successfully")

    def _handle_help(self, args: List[str]) -> None:
        """
        Handle 'help' command to display available commands.

        Args:
            args: No arguments expected
        """
        help_text = """
[bold cyan]Available Commands:[/bold cyan]

  [bold]add[/bold] <title> [--desc <description>]
      Create a new todo with the given title and optional description
      Example: add "Buy groceries" --desc "Milk, bread, eggs"

  [bold]list[/bold]
      Display all todos in a formatted table
      Example: list

  [bold]update[/bold] <id> [--title <new_title>] [--desc <new_description>]
      Update an existing todo's title or description
      Example: update abc-123 --title "Buy organic groceries"

  [bold]toggle[/bold] <id>
      Toggle the completion status of a todo (pending <-> complete)
      Example: toggle abc-123

  [bold]delete[/bold] <id>
      Delete a todo permanently
      Example: delete abc-123

  [bold]help[/bold]
      Display this help message
      Example: help

  [bold]exit[/bold] / [bold]quit[/bold]
      Exit the interactive session
      Example: exit
"""
        self.formatter.console.print(help_text)

    def _handle_exit(self, args: List[str]) -> None:
        """
        Handle 'exit' or 'quit' command to terminate the session.

        Args:
            args: No arguments expected
        """
        self._exit_session()

    def _exit_session(self) -> None:
        """Set the running flag to False to exit the REPL loop."""
        self.running = False

# Evolution of Todo - Phase I: CLI Application

[![Python Version](https://img.shields.io/badge/python-3.13%2B-blue)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Code Style](https://img.shields.io/badge/code%20style-ruff-000000.svg)](https://github.com/astral-sh/ruff)

A production-quality command-line todo application built with Python 3.13+, featuring a clean 4-layer architecture and both single-command and interactive REPL modes.

**Part of**: Panaversity Hackathon II - Evolution of Todo (Console to Cloud)
**Developer**: Muhammad Taha Khan

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
  - [Interactive Mode](#interactive-mode)
  - [Single-Command Mode](#single-command-mode)
- [Development](#development)
- [Project Structure](#project-structure)
- [Technical Details](#technical-details)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [License](#license)
- [Author](#author)

---

## 🎯 Overview

**Evolution of Todo** is a multi-phase project demonstrating modern software engineering practices, from a simple CLI application to a cloud-native microservices architecture. Phase I focuses on building a solid foundation with clean architecture, comprehensive error handling, and an excellent terminal user experience.

### What Makes This Special?

- **Spec-Driven Development**: Every feature is fully specified before implementation
- **4-Layer Architecture**: Clear separation of concerns (CLI → Application → Domain → Repository)
- **Rich Terminal UX**: Beautiful tables with ANSI colors and Unicode symbols
- **Dual Interface**: Both interactive REPL mode and single-command mode
- **Production Quality**: Type hints, docstrings, validation, and error handling throughout

---

## ✨ Features

### Core Functionality

- ✅ **Create** todos with title and optional description
- ✅ **List** all todos in a formatted table with color-coded status
- ✅ **Update** todo title and description
- ✅ **Toggle** completion status (Pending ↔ Complete)
- ✅ **Delete** todos by ID
- ✅ **Interactive Mode** - REPL-style session for multiple operations
- ✅ **Rich Formatting** - Unicode icons (●, ✓, ✗) and ANSI colors

### User Experience

- **Visual Feedback**: Immediate confirmation for every operation
- **Error Messages**: Clear, actionable error messages for invalid input
- **Help System**: Built-in `help` command with examples
- **Graceful Handling**: Ctrl+C and Ctrl+D handled smoothly
- **Professional Output**: Rich table formatting with proper alignment

---

## 🏗️ Architecture

This application follows a strict **4-layer architecture** pattern:

```
┌─────────────────────────────────────────┐
│          CLI Layer (src/cli/)           │
│  • Interactive Session (REPL)           │
│  • Command Line Parser                  │
│  • Rich Formatter                       │
├─────────────────────────────────────────┤
│     Application Layer (src/application/) │
│  • TodoService (Business Logic)         │
│  • Validation Rules                     │
├─────────────────────────────────────────┤
│       Domain Layer (src/domain/)        │
│  • Todo Entity (Data Model)             │
│  • Custom Exceptions                    │
├─────────────────────────────────────────┤
│     Repository Layer (src/repository/)  │
│  • ITodoRepository Interface            │
│  • MemoryTodoRepository (In-Memory)     │
└─────────────────────────────────────────┘
```

**Key Principles**:
- Each layer only depends on layers below it
- Business logic isolated from UI concerns
- In-memory storage abstracted behind interface (future: swap to database)
- Domain entities have no dependencies

---

## 📦 Prerequisites

Before you begin, ensure you have the following installed:

### Required

- **Python 3.13 or higher**
  - Check: `python3 --version`
  - Install: [python.org/downloads](https://www.python.org/downloads/)

- **UV Package Manager** (recommended) or pip
  - Check: `uv --version`
  - Install: `curl -LsSf https://astral.sh/uv/install.sh | sh`
  - Alternative: Use `pip` (see [Installation](#installation))

### Optional

- **Git** (for cloning and version control)
  - Check: `git --version`
  - Install: [git-scm.com](https://git-scm.com/)

### System Compatibility

- ✅ Linux (Ubuntu, Debian, Fedora, etc.)
- ✅ macOS (10.15+)
- ✅ Windows (WSL2 recommended)
- ✅ Windows (native with minor adjustments)

---

## 🚀 Installation

### Option 1: Using UV (Recommended)

```bash
# Clone the repository
git clone <repository-url>
cd todo_console_app

# Install dependencies with UV
uv sync

# Verify installation
uv run python3 -m src.main --help
```

### Option 2: Using pip

```bash
# Clone the repository
git clone <repository-url>
cd todo_console_app

# Create virtual environment
python3 -m venv .venv

# Activate virtual environment
# Linux/macOS:
source .venv/bin/activate
# Windows:
.venv\Scripts\activate

# Install dependencies
pip install rich>=14.2.0

# Verify installation
python3 -m src.main --help
```

### Option 3: Development Setup

```bash
# Clone the repository
git clone <repository-url>
cd todo_console_app

# Install with development dependencies
uv sync --group dev

# Install pre-commit hooks (optional)
# This enables automatic code formatting and linting
uv run ruff check src/
```

---

## 💻 Usage

### Interactive Mode

The interactive mode provides a REPL-style interface for managing todos within a single session:

```bash
# Start interactive mode
uv run python3 -m src.main interactive
```

**Example Session**:

```
Welcome to Todo Interactive Mode!
Type 'help' for available commands or 'exit' to quit.

todo> add "Buy groceries" --desc "Milk, eggs, bread"
✓ Task added successfully: Buy groceries (abc-123-def-456...)

todo> add "Study Python"
✓ Task added successfully: Study Python (xyz-789-uvw-012...)

todo> list
                            Todo List
┏━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━┳━━━━━━━━━━━┓
┃ ID                     ┃   Status   ┃ Title          ┃ Descripti…┃
┡━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━╇━━━━━━━━━━━┩
│ abc-123-def-456...     │ ● Pending  │ Buy groceries  │ Milk, eg… │
│ xyz-789-uvw-012...     │ ● Pending  │ Study Python   │           │
└────────────────────────┴────────────┴────────────────┴───────────┘

todo> toggle abc-123-def-456
Task marked as complete ✓

todo> help
Available Commands:

  add <title> [--desc <description>]
      Create a new todo with the given title and optional description
      Example: add "Buy groceries" --desc "Milk, bread, eggs"

  list
      Display all todos in a formatted table
      Example: list

  update <id> [--title <new_title>] [--desc <new_description>]
      Update an existing todo's title or description
      Example: update abc-123 --title "Buy organic groceries"

  toggle <id>
      Toggle the completion status of a todo (pending <-> complete)
      Example: toggle abc-123

  delete <id>
      Delete a todo permanently
      Example: delete abc-123

  help
      Display this help message

  exit / quit
      Exit the interactive session

todo> exit
Goodbye! 👋
```

### Single-Command Mode

For quick operations or scripting, use single-command mode:

```bash
# Add a todo
uv run python3 -m src.main add "Buy milk"
uv run python3 -m src.main add "Write documentation" --desc "Update README"

# List all todos
uv run python3 -m src.main list

# Toggle completion status
uv run python3 -m src.main toggle <todo-id>

# Update a todo
uv run python3 -m src.main update <todo-id> --title "Buy organic milk"
uv run python3 -m src.main update <todo-id> --desc "Updated description"

# Delete a todo
uv run python3 -m src.main delete <todo-id>
```

### Getting Help

```bash
# View all available commands
uv run python3 -m src.main --help

# Get help for a specific command
uv run python3 -m src.main add --help
```

---

## 🛠️ Development

### Code Quality Tools

This project uses **Ruff** for linting and formatting:

```bash
# Run linter
uv run ruff check src/

# Auto-fix issues
uv run ruff check --fix src/

# Format code
uv run ruff format src/
```

### Project Standards

- **Type Hints**: All functions have complete type annotations
- **Docstrings**: Google-style docstrings for all modules, classes, and functions
- **Line Length**: Maximum 100 characters
- **Error Handling**: Explicit validation with custom exceptions
- **No Silent Failures**: All errors are caught and reported to the user

### Running Tests

```bash
# Currently Phase I uses manual testing
# See specs/001-cli-todo-app/quickstart.md for test scenarios
```

---

## 📁 Project Structure

```
todo_console_app/
├── src/
│   ├── __init__.py
│   ├── main.py                    # Entry point
│   ├── cli/
│   │   ├── __init__.py
│   │   ├── app.py                 # CLI command handlers (legacy)
│   │   ├── formatter.py           # Rich formatting utilities
│   │   └── interactive.py         # Interactive REPL session
│   ├── application/
│   │   ├── __init__.py
│   │   └── services.py            # Business logic and validation
│   ├── domain/
│   │   ├── __init__.py
│   │   ├── models.py              # Todo entity
│   │   └── exceptions.py          # Custom exceptions
│   └── repository/
│       ├── __init__.py
│       ├── base.py                # Repository interface
│       └── memory_repo.py         # In-memory implementation
├── specs/
│   └── 001-cli-todo-app/          # Design documents
│       ├── spec.md                # Feature specification
│       ├── plan.md                # Implementation plan
│       ├── tasks.md               # Task breakdown
│       ├── data-model.md          # Entity definitions
│       ├── quickstart.md          # Manual test scenarios
│       └── contracts/             # API contracts
├── history/
│   └── prompts/                   # Prompt history records (PHRs)
├── .specify/                      # SpecKit Plus templates and scripts
├── pyproject.toml                 # Project configuration
├── .gitignore                     # Git ignore patterns
└── README.md                      # This file
```

---

## 🔧 Technical Details

### Dependencies

- **Python**: 3.13+
- **Rich**: 14.2.0+ (Terminal formatting and tables)

### Data Model

**Todo Entity**:
- `id`: UUID (auto-generated, unique identifier)
- `title`: String (1-200 characters, required)
- `description`: String (max 1000 characters, optional)
- `completed`: Boolean (default: False)
- `created_at`: Datetime (UTC, auto-generated)

### Validation Rules

- Title cannot be empty or whitespace-only
- Title must not exceed 200 characters
- Description must not exceed 1000 characters
- UUIDs are validated before operations

### Performance

- **Startup Time**: < 200ms
- **List Operation**: O(n) where n = number of todos
- **CRUD by ID**: O(1) (dictionary lookup)
- **Memory**: Minimal (in-memory storage)

---

## 🗺️ Roadmap

This is Phase I of a 5-phase evolution:

| Phase | Description | Status |
|-------|-------------|--------|
| **Phase I** | In-Memory CLI App | ✅ **Complete** |
| Phase II | Full-Stack Web App (Next.js + FastAPI + PostgreSQL) | 🔜 Planned |
| Phase III | AI-Powered Chatbot (OpenAI Agents SDK + MCP) | 📋 Planned |
| Phase IV | Local Kubernetes Deployment (Minikube) | 📋 Planned |
| Phase V | Cloud Production (DOKS + Kafka + Dapr) | 📋 Planned |

### Phase I Achievements

- ✅ Clean 4-layer architecture
- ✅ Interactive REPL mode
- ✅ Rich terminal formatting
- ✅ Comprehensive error handling
- ✅ Type hints and documentation
- ✅ Production-quality code

---

## 🤝 Contributing

This is a learning project for the Panaversity Hackathon II. While it's primarily for educational purposes, suggestions and feedback are welcome!

### Development Workflow

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes following the code standards
4. Run linter: `uv run ruff check src/`
5. Test your changes manually
6. Commit your changes (`git commit -m 'Add amazing feature'`)
7. Push to the branch (`git push origin feature/amazing-feature`)
8. Open a Pull Request

### Code Standards

- Follow the existing 4-layer architecture
- Add type hints to all functions
- Write Google-style docstrings
- Keep lines under 100 characters
- Handle errors explicitly (no silent failures)

---

## 📄 License

This project is part of the Panaversity Hackathon II educational initiative.

---

## 👨‍💻 Author

**Muhammad Taha Khan**

- 📧 Email: [tahakhalid317@gmail.com](mailto:tahakhalid317@gmail.com)
- 💼 LinkedIn: [linkedin.com/in/taha-khan-306750329](https://www.linkedin.com/in/taha-khan-306750329)
- 🎓 Panaversity Hackathon II Participant

---

## 🙏 Acknowledgments

- **Panaversity** - For organizing Hackathon II
- **Rich Library** - For beautiful terminal formatting
- **UV** - For fast Python package management
- **Claude Code** - For AI-assisted development and spec-driven workflow

---

## 📞 Support

For questions, issues, or feedback:

- 📧 Email: [tahakhalid317@gmail.com](mailto:tahakhalid317@gmail.com)
- 💼 LinkedIn: [Muhammad Taha Khan](https://www.linkedin.com/in/taha-khan-306750329)
- 📂 GitHub Issues: Open an issue for bug reports or feature requests
- 📖 Documentation: Check `specs/001-cli-todo-app/spec.md` for detailed specifications

---

**Built with ❤️ using Spec-Driven Development and AI-Native Workflows**

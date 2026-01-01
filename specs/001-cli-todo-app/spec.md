# Feature Specification: In-Memory CLI Todo Application

**Feature Branch**: `001-cli-todo-app`
**Created**: 2025-12-31
**Status**: Draft
**Input**: User description: "# Phase I Specification — CLI Todo Application..."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Create and List Todos (Priority: P1)

As a user, I want to add new tasks and view them in a clear list so that I can keep track of my work.

**Why this priority**: Core functionality required for any task management system.

**Independent Test**: Add a task with a title and description, then list todos to verify it appears with the correct status.

**Acceptance Scenarios**:

1. **Given** the application is running, **When** I add a todo with title "Buy milk", **Then** the system confirms creation and I see it in the list as "pending".
2. **Given** a todo exists, **When** I view the list, **Then** I see a formatted table with unicode icons and color-coded statuses.

---

### User Story 2 - Task Lifecycle Management (Priority: P2)

As a user, I want to update, toggle, and delete tasks so that my list accurately reflects my current progress.

**Why this priority**: Essential for maintaining an accurate and relevant task list.

**Independent Test**: Select an existing task, change its title, mark it as complete, and then delete it, verifying the state at each step.

**Acceptance Scenarios**:

1. **Given** a task "Study Python", **When** I toggle its status, **Then** it changes from "pending" (yellow) to "complete" (green with ✓ icon).
2. **Given** a task marked for deletion, **When** I confirm deletion, **Then** the task no longer appears in the list.

---

### Edge Cases

- **Empty Input**: System must handle attempts to create todos with empty titles by showing a clear error message.
- **Malformed IDs**: When updating or deleting, providing a non-existent or malformed ID must be handled gracefully without crashing.
- **Large Lists**: The tabular display should remain aligned even with varying title lengths.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow creating a Todo with a unique ID, title (mandatory), and description (optional).
- **FR-002**: System MUST display all Todos in a formatted table using ANSI colors and Unicode symbols for status.
- **FR-003**: System MUST permit updating the title and description of an existing Todo.
- **FR-004**: System MUST allow toggling the completion status of a Todo (Pending <-> Complete).
- **FR-005**: System MUST allow deleting a Todo by its ID.

### Key Entities *(include if feature involves data)*

- **Todo**: Represents a single task.
    - `id`: UUID (Unique Identifier)
    - `title`: String (1-200 characters)
    - `description`: Optional String (max 1000 characters)
    - `completed`: Boolean (Default: False)
    - `created_at`: Datetime (UTC)

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can list 100+ tasks in under 200ms.
- **SC-002**: 100% of invalid user inputs (e.g., empty titles, invalid IDs) are caught with descriptive error messages instead of exceptions.
- **SC-003**: Every todo operation (create, list, update, delete) provides immediate visual feedback to the user.
- **SC-004**: The application maintains a strict 4-layer architecture as verified by code review (CLI -> Application -> Domain -> Repository).

---

## Amendment: Interactive CLI Mode (Phase I Extension)

**Added**: 2026-01-01
**Rationale**: Enhance user experience by providing a REPL-style interactive session for managing todos without repeatedly invoking the CLI command.

### User Story 3 - Interactive Session Management (Priority: P2)

As a user, I want to enter an interactive mode where I can perform multiple todo operations in a single session without re-running the command each time.

**Why this priority**: Improves usability and workflow efficiency for users managing multiple tasks in succession.

**Independent Test**: Launch interactive mode, add multiple todos, list them, toggle statuses, and exit gracefully, verifying that all operations persist within the session.

**Acceptance Scenarios**:

1. **Given** I run `python3 -m src.main interactive`, **When** the session starts, **Then** I see a welcome message and a `todo>` prompt.
2. **Given** I am in interactive mode, **When** I type `add "Buy groceries"`, **Then** the task is created and I remain in the session with the prompt displayed again.
3. **Given** I have multiple todos, **When** I type `list`, **Then** all todos are displayed in the same rich formatted table as the standard CLI mode.
4. **Given** I want to leave, **When** I type `exit` or `quit`, **Then** the session terminates gracefully with a goodbye message.

### Additional Functional Requirements

- **FR-006**: System MUST provide an `interactive` subcommand that launches a REPL-style session.
- **FR-007**: In interactive mode, the system MUST accept commands: `add`, `list`, `update`, `toggle`, `delete`, `help`, `exit`, `quit`.
- **FR-008**: The interactive session MUST maintain in-memory state across multiple operations until the user exits.
- **FR-009**: All commands in interactive mode MUST use the same underlying service layer and repository as the standard CLI commands.
- **FR-010**: Interactive mode MUST display a `todo>` prompt after each operation to indicate readiness for the next command.
- **FR-011**: The `help` command MUST display available commands and their usage within the interactive session.

### Interactive Mode Edge Cases

- **Unknown Commands**: Typing an unrecognized command should display a helpful error message and redisplay the prompt.
- **Empty Input**: Pressing Enter without typing a command should redisplay the prompt without error.
- **Malformed Arguments**: Commands with incorrect arguments (e.g., `add` without a title) should show usage help specific to that command.
- **Graceful Exit**: Both `exit` and `quit` commands should terminate the session cleanly without errors or stack traces.

### Success Criteria for Interactive Mode

- **SC-005**: Users can enter interactive mode and execute at least 10 consecutive operations without the session crashing.
- **SC-006**: The `help` command displays clear, concise usage information for all available commands.
- **SC-007**: Invalid commands or arguments result in helpful error messages and keep the session active (no crashes).
- **SC-008**: The interactive session maintains consistent formatting and user experience with the standard CLI mode.

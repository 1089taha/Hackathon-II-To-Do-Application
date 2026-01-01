# Tasks: In-Memory CLI Todo Application

**Input**: Design documents from `/specs/001-cli-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan (src/domain, src/application, src/repository, src/cli)
- [x] T002 Initialize Python project with UV and install `rich` dependency
- [x] T003 [P] Configure linting and formatting tools (ruff) in `pyproject.toml`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure and domain definitions that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create Todo entity with UUID, title, description, completed, and created_at in `src/domain/models.py`
- [x] T005 [P] Implement custom `ValidationError` in `src/domain/exceptions.py`
- [x] T006 [P] Define `ITodoRepository` interface in `src/repository/base.py`
- [x] T007 Define `ITodoService` interface in `src/application/services.py`
- [x] T008 Implement `MemoryTodoRepository` in `src/repository/memory_repo.py`

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Create and List (Priority: P1) 🎯 MVP

**Goal**: Allow users to add new tasks and view them in a styled CLI table

**Independent Test**: Use CLI to add "Buy milk" and then list items; verify output formatting and presence of the item.

### Implementation for User Story 1

- [x] T009 [US1] Implement `create_todo` and `list_todos` in `src/application/services.py`
- [x] T010 [US1] Create CLI entry point in `src/cli/app.py` with `add` and `list` commands
- [x] T011 [US1] Implement styled table formatter using `rich` in `src/cli/formatter.py`
- [x] T012 [US1] Add basic validation handling for empty titles in `src/application/services.py`

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Task Lifecycle (Priority: P2)

**Goal**: Allow users to update, toggle, and delete existing tasks

**Independent Test**: Complete the full CRUD lifecycle for a task using CLI commands.

### Implementation for User Story 2

- [x] T013 [US2] Implement `update_todo`, `toggle_todo`, and `delete_todo` in `src/application/services.py`
- [x] T014 [US2] Add `update`, `toggle`, and `delete` commands to `src/cli/app.py`
- [x] T015 [US2] update styled table formatter to handle toggled status icons (✓ ✗) in `src/cli/formatter.py`
- [x] T016 [US2] Add error handling for non-existent IDs in `src/cli/app.py`

**Checkpoint**: All user stories should now be independently functional

---

## Phase 5: Polish & Cross-Cutting Concerns

**Purpose**: Final refinements and verification

- [x] T017 [P] Ensure type hints are complete across all `src/` files
- [x] T018 Record final demo usage scenarios as per `quickstart.md`
- [x] T019 Final Git commit with message `[Phase I] CLI Todo Application`

---

## Dependencies & Execution Order

- **Setup (Phase 1)** -> **Foundational (Phase 2)** (Blocks all)
- **Foundational (Phase 2)** -> **User Story 1 (Phase 3)**
- **User Story 1 (Phase 3)** -> **User Story 2 (Phase 4)** (Integration/Lifecycle)
- **User Story 2 (Phase 4)** -> **Polish (Phase 5)**

## Implementation Strategy

1. **Phase 1 & 2**: Establish the 4-layer structure first.
2. **Phase 3 (MVP)**: Focus on the "Happy Path" for Create and List.
3. **Phase 4**: Add the mutation features to complete the Phase I requirements.
4. **Phase 5**: Ensure compliance with "No manual code" and "Polish" rules.

---

## Phase 6: Interactive CLI Mode (Amendment - 2026-01-01)

**Goal**: Provide a REPL-style interactive session for managing todos within a single runtime session

**Independent Test**: Launch `python3 -m src.main interactive`, execute multiple commands (add, list, toggle, delete), and verify session state persistence and graceful exit.

### Implementation for Interactive Mode

- [x] T020 [US3] Create `InteractiveSession` class in `src/cli/interactive.py` to manage REPL loop
- [x] T021 [US3] Implement command parser and dispatcher for interactive commands in `InteractiveSession`
- [x] T022 [US3] Add `interactive` subcommand to `src/main.py` that instantiates and runs `InteractiveSession`
- [x] T023 [US3] Implement `help` command handler that displays available commands and usage
- [x] T024 [US3] Add graceful exit handling for `exit` and `quit` commands in interactive mode
- [x] T025 [US3] Ensure all interactive commands (`add`, `list`, `update`, `toggle`, `delete`) reuse existing service layer
- [x] T026 [US3] Add error handling for unknown commands and malformed arguments in interactive mode
- [x] T027 [US3] Display welcome message and `todo>` prompt in interactive session

**Checkpoint**: Interactive mode should be fully functional with persistent session state and graceful error handling

---

## Updated Dependencies & Execution Order

- **Setup (Phase 1)** -> **Foundational (Phase 2)** (Blocks all)
- **Foundational (Phase 2)** -> **User Story 1 (Phase 3)**
- **User Story 1 (Phase 3)** -> **User Story 2 (Phase 4)** (Integration/Lifecycle)
- **User Story 2 (Phase 4)** -> **Polish (Phase 5)**
- **User Story 2 (Phase 4)** -> **Interactive Mode (Phase 6)** (Extends CLI with REPL interface)

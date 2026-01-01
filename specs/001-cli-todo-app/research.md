# Research: 001-cli-todo-app

## Decision 1: UI Library Selection
- **Decision**: Use `rich` for CLI formatting and tables.
- **Rationale**: `rich` provides out-of-the-box support for ANSI colors, Unicode symbols, and beautifully aligned tables, directly solving several non-functional requirements (UX) from the spec. It is lightweight enough to meet the < 200ms startup goal.
- **Alternatives considered**:
    - `colorama` + manual tabular alignment: Rejected because `rich` is more powerful and standard for modern Python CLI apps.
    - `tabulate`: Rejected because it handles table formatting but not the wider UI/styling needs like `rich` does.

## Decision 2: ID Generation
- **Decision**: Use `uuid.uuid4` for Todo IDs.
- **Rationale**: The spec requires UUID-based access. `uuid4` is the standard for random unique identifiers in Python.
- **Alternatives considered**:
    - Auto-incrementing integers: Rejected as the spec explicitly asked for UUIDs.

## Decision 3: Project Management & Dependencies
- **Decision**: Use `uv` for package management.
- **Rationale**: The Project Constitution (Phase I) requires `uv`. It is extremely fast, supporting the performance goals.
- **Alternatives considered**: `poetry`, `pipenv`. Rejected per Constitution Rule #1.

## Decision 4: Layered Communication
- **Decision**: Domain entities and basic Python types (str, bool) will pass between layers.
- **Rationale**: Keeps the architecture clean while minimizing the overhead of complex DTOs for a small CLI app.
- **Alternatives considered**:
    - Layer-specific DTOs/Value Objects: Rejected as premature for Phase I complexity.

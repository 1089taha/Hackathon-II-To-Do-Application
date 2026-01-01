# Quickstart: 001-cli-todo-app

## Setup
```bash
uv sync
```

## Manual Validation Scenarios

### Scenario 1: Create and List
1. Run: `uv run src/cli/app.py add "Buy groceries" --desc "Milk, Eggs, Bread"`
2. Verify: Success message includes a UUID.
3. Run: `uv run src/cli/app.py list`
4. Verify: Table shows "Buy groceries" with status "Pending" (Yellow ●).

### Scenario 2: Toggle Status
1. Run: `uv run src/cli/app.py list` (copy UUID)
2. Run: `uv run src/cli/app.py toggle <UUID>`
3. Verify: Status changes to "Complete" (Green ✓).

### Scenario 3: Error Handling
1. Run: `uv run src/cli/app.py add ""`
2. Verify: Error message "Title cannot be empty".
3. Run: `uv run src/cli/app.py delete "invalid-uuid"`
4. Verify: Error message "Invalid UUID format".

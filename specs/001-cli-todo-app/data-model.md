# Data Model: 001-cli-todo-app

## Entities

### Todo
Represents a single task in the system.

| Field | Type | Description | Validation |
|-------|------|-------------|------------|
| id | UUID | Unique identifier | Must be valid UUID v4 |
| title | str | Task headline | 1-200 chars, non-empty |
| description | str (opt) | Detailed notes | Max 1000 chars |
| completed | bool | Completion status | Boolean |
| created_at | datetime | Creation timestamp | UTC, auto-generated |

## State Transitions

- **Creation**: `Status: Pending`
- **Toggle (Pending -> Completed)**: Marks `completed = True`
- **Toggle (Completed -> Pending)**: Marks `completed = False`
- **Update**: Modifies `title` or `description` while preserving `id` and `created_at`.
- **Deletion**: Removes entity from storage.

## Validation Rules

1. **Title Required**: Attempts to create a Todo with an empty or whitespace-only title must trigger a `ValidationError`.
2. **Title Length**: Title MUST NOT exceed 200 characters.
3. **Description Length**: Description MUST NOT exceed 1000 characters.
4. **UUID Integrity**: Repository MUST enforce unique UUIDs (though highly unlikely to collide).

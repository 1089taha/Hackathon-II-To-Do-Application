class ValidationError(Exception):
    """Raised when task validation fails."""
    pass

class TodoNotFoundError(Exception):
    """Raised when a requested todo is not found."""
    pass

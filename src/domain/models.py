from dataclasses import dataclass, field
from datetime import datetime
from uuid import UUID, uuid4
from typing import Optional

@dataclass
class Todo:
    """
    Represents a single task in the system.

    Attributes:
        id: Unique identifier (UUID v4)
        title: Task headline (1-200 characters)
        description: Detailed notes (max 1000 characters)
        completed: Completion status
        created_at: Creation timestamp (UTC)
    """
    title: str
    description: Optional[str] = None
    id: UUID = field(default_factory=uuid4)
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.utcnow)

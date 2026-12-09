from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class Task:
    # category: str
    body: str
    completed: bool = False
    date_created: datetime = field(default_factory=datetime.now)

    def __str__(self):
        return self.body


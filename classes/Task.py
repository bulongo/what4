from dataclasses import dataclass
from datetime import datetime

@dataclass
class Task:
    # category: str
    body: str
    completed: bool = False
    date_created = datetime.now()

    def __str__(self):
        return self.body


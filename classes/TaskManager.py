import json
from pathlib import Path
from .Task import Task

class TaskManager:
    def __init__(self,filename="tasks.json"):
        self.filename = filename
        self.tasks = []
        self.load()

    def add(self,task):
        print(f"are you sure you want to {task}?")
        return "We are adding to the dic"

    def delete(self):
        return "Let's delete this"

    def edit(self):
        return "which one will we edit now"

    def save(self):
        return "saving the file"

    def load(self):
        try:
            with open(self.filename,"r") as f:
                if((Path(self.filename).stat().st_size) == 0):
                    print("You have no tasks")
                else:
                    self.tasks = [Task(**d) for d in json.load(f)]
                    self._no_of_tasks = len(self.tasks)
        except FileNotFoundError:
            self.tasks = []

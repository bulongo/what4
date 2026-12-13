import json
from dataclasses import asdict
from pathlib import Path
from .Task import Task

class TaskManager:
    def __init__(self,filename="tasks.json"):
        self.filename = filename
        self.saved_tasks = []
        self.new_tasks = []
        self.load()
        # self._no_of_tasks = len(self.tasks)

    def add(self):
        task_body = input("Task: ")
        new_task = Task(task_body)
        self.new_tasks.append(new_task)
        # self.tasks.append(new_task)
        choice = input("would you like to add more tasks (y/n): ")

        if(choice == "y"):
            self.add()
        elif(choice == "n"):
            save_and_exit = input("would you like to save and exit(y) or just exit(n)?: ")
            if(save_and_exit.upper() == 'Y'):
                # print(Tasks)
                data = [{**asdict(t)} for t in self.new_tasks]
                for i in range(len(data)):
                    self.saved_tasks.append(data[i])
                    with open("tasks.json","w",encoding="utf-8") as g:
                        json.dump(self.saved_tasks, g, indent=4, default=str)
            else:
                exit()
        else:
            print("Invalid option. please choose between 'y' and 'n': ")
            print(self.tasks)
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
                    print("File is empty")
                else:
                    self.saved_tasks = [d for d in json.load(f)]

        except FileNotFoundError:
            self.tasks = []

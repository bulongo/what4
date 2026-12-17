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

    def edit(self):
        print("") 
        print("You are now in EDIT mode.")
        all_tasks = self.saved_tasks
        task_number = int(input("Select task(by number) that you would like to edit: "))
        print(all_tasks[task_number - 1])
        new_task = input("What would you like to change it to?: ")
        all_tasks[task_number - 1]["body"] = new_task
        with open("tasks.json", "w", encoding="utf-8") as f:
            json.dump(all_tasks,f,indent=4)
        print(f"Task saved")

    def delete(self):
        print("You are in DELETE mode")
        # show_tasks(Tasks)
        all_tasks = self.saved_tasks
        ## DELETE ALL TASKS
        task_number = input("Enter task number or enter 'A' to delete 'ALL TASKS': ")
        if(task_number == "A" or task_number == "a"):
            final_choice = input("ARE YOU SURE?!(y/n)")
            if(final_choice.capitalize() == "Y"):
                with open(".backup_tasks.json","w",encoding="utf-8") as b:
                    json.dump(all_tasks,b)
                    print(f'Your tasks have been backed up to {b.name}')
                    all_tasks = []
                    with open("tasks.json","w",encoding="utf-8") as f:
                        json.dump(all_tasks,f)
            # return
        else:
        ## DELETE ONE TASK
            task_number = int(task_number)
            all_tasks.remove(all_tasks[task_number - 1])
            with open("tasks.json", "w", encoding="utf-8") as f:
                json.dump(all_tasks,f,indent=4)
            print(f"Tasks updated")
            # show_tasks(Tasks)
            back_to_app = input("Would you like to continue(y) or quit(n)?: ")
            if(back_to_app == "y" or back_to_app == "Y"):
                from action_selector import action_selector
                action_selector(self)
            else:
                from functions.exiter import exiter
                exiter()

    def load(self):
        try:
            with open(self.filename,"r") as f:
                if((Path(self.filename).stat().st_size) == 0):
                    print("File is empty")
                else:
                    self.saved_tasks = [d for d in json.load(f)]

        except FileNotFoundError:
            self.tasks = []

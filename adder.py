import json
from dataclasses import asdict
from classes.Task import Task
from functions.clear import clear
from functions.exiter import exiter

def adder(Tasks):
    # task_title = input("Add task category: ")
    task_body = input("Task: ")
    new_task = Task(task_body)
    Tasks.append(new_task)
    clear()

# need to refactor code so that when the user selects add, the are only prompted to add the task or exit, not ask if they want to add the task.


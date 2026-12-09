# Remember to put delete all, but back them up somewhere and the after a while delete. 
# But also ask user if they are sure before deleting

import json
from show_tasks import show_tasks
from load_tasks import load_tasks


def deleter(Tasks):
    print("You are in DELETE mode")
    show_tasks(Tasks)
    all_tasks = load_tasks()
    task_number = input("Enter task number or enter 'A' to delete 'ALL TASKS': ")
    if(task_number == "A" or task_number == "a"):
        final_choice = input("ARE YOU SURE?!(y/n)")
        if(final_choice == "Y" or final_choice == "y"):
            with open(".backup_tasks.json","w",encoding="utf-8") as b:
                json.dump(all_tasks,b)
                print('Your tasks have been backed up at .backup_tasks.json')
                all_tasks = []
                with open("tasks.json","w",encoding="utf-8") as f:
                    json.dump(all_tasks,f)
        return
    else:
        task_number = int(task_number)
        all_tasks.remove(all_tasks[task_number - 1])
        with open("tasks.json", "w", encoding="utf-8") as f:
            json.dump(all_tasks,f,indent=4)
        print(f"Tasks updated")
        show_tasks(Tasks)
        back_to_app = input("Would you like to continue(y) or quit(n)?: ")
        if(back_to_app == "y" or back_to_app == "Y"):
            from action_selector import action_selector
            action_selector(Tasks)
        else:
            from functions.exiter import exiter
            exiter()

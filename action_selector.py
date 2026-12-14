def action_selector(manager):
        action = input("(A)dd a task, (E)dit, (V)iew, (D)elete or e(X)it?: ")
        if(action == "A" or action =="a"):
            manager.add()
        elif(action == "E" or action == "e"):
            manager.edit()
        elif(action == "V" or action == "v"):
            # will change this to just be in the class TaskManager
            from show_tasks import show_tasks
            show_tasks(manager.saved_tasks)
            action_selector(manager)
        elif(action == "D" or action == "d"):
            manager.delete()
        elif(action == "X" or action == "x"):
            from functions.exiter import exiter
            exiter()

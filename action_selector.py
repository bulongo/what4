def action_selector(manager):
        action = input("(A)dd a task, (E)dit, (V)iew, (D)elete or e(X)it?: ")
        if(action == "A" or action =="a"):
            manager.add()
        elif(action == "E" or action == "e"):
            from editor import editor
            editor(Tasks)
        elif(action == "V" or action == "v"):
            from show_tasks import show_tasks
            show_tasks(manager.tasks)
            action_selector(Tasks)
        elif(action == "D" or action == "d"):
            from deleter import deleter
            deleter(Tasks)
        elif(action == "X" or action == "x"):
            from functions.exiter import exiter
            exiter()


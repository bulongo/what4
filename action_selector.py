def action_selector(Tasks):
        action = input("Would you like to (A)dd a task, (E)dit, (V)iew, (D)elete or e(X)it?: ")
        if(action == "A" or action =="a"):
            from adder import adder
            adder(Tasks)
        elif(action == "E" or action == "e"):
            from editor import editor
            editor(Tasks)
        elif(action == "V" or action == "v"):
            from show_tasks import show_tasks
            show_tasks(Tasks)
            action_selector(Tasks)
        elif(action == "D" or action == "d"):
            from deleter import deleter
            deleter(Tasks)
        elif(action == "X" or action == "x"):
            from functions.exiter import exiter
            exiter()


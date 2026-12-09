################## WHAT4 #################

import json
import time
import argparse
from pathlib import Path
from dataclasses import dataclass, asdict
from classes import TaskManager,Task

## custom modules ##
# from functions.clear import clear
from action_selector import action_selector
# from save_tasks import save_tasks
from show_tasks import show_tasks
# from load_tasks import load_tasks
Tasks = []

parser = argparse.ArgumentParser()
parser.add_argument("--show",help="show all tasks")
args = parser.parse_args()

print(args)

print("WHAT4")
manager = TaskManager()

if(args.show == "show"):
    show_tasks(manager.tasks)
else:
    action_selector(Tasks)

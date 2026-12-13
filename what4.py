################## WHAT4 #################

import json
import time
import argparse
from pathlib import Path
from dataclasses import dataclass, asdict
from classes import TaskManager,Task

from action_selector import action_selector
# from save_tasks import save_tasks
from show_tasks import show_tasks
Tasks = []

parser = argparse.ArgumentParser()
parser.add_argument("--action",choices=["show","interactive"],default="interactive")
args = parser.parse_args()

# print(args)

print("WHAT4")
manager = TaskManager()
Tasks = list(manager.tasks)

print(Tasks)

show_tasks(Tasks)

# if(args.action == "show"):
#     show_tasks(Tasks)
#     action_selector(Tasks)
#
# action_selector(Tasks)

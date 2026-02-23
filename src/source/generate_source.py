from src.models import Task
from typing import List
from src.constants import payloads_example
import random

class GeneratorSource:
    """генератор задач"""
    def __init__(self,count_task:int):
        self.count_task = count_task

    def get_tasks(self)->List[Task]:
        tasks=[]
        for i in range(0,self.count_task):
            task_id=str(random.randint(111111,999999))
            task_payload = random.choice(payloads_example)
            tasks.append(Task(id=task_id,payload=task_payload))
        return tasks

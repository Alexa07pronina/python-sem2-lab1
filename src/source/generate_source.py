from src.models import Task
from typing import List,Optional
from src.constants import payloads_example
import random

class GeneratorSource:
    """генератор задач"""
    def __init__(self,count_task:int,seed: Optional[int] = None):
        self.count_task = count_task
        self._seed = seed

    def get_tasks(self)->List[Task]:
        if self._seed is not None:
            random.seed(self._seed)
        tasks=[]
        for i in range(0,self.count_task):
            task_id=str(random.randint(111111,999999))
            task_payload = random.choice(payloads_example)
            tasks.append(Task(id=task_id,payload=task_payload))
        return tasks

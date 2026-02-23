from src.models import Task
from typing import List

class FakeApiSource:
    """API заглушка"""
    def __init__(self,url:str):
        self.url = url
        self._task = [
            Task(id="11",payload={"status": "ok"}),
            Task(id="22",payload={"status": "ok"}),
            Task(id="33",payload={"status": "error", "error": 500})
        ]
    def get_tasks(self) -> List[Task]:
        return self._task

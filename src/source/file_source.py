from src.models import Task
from typing import List
import json

class FileSource:
    """Задачи из файла"""
    def __init__(self,filename:str):
        self.filename = filename

    def get_tasks(self) -> List[Task]:
        try:
            with open(self.filename,'r',encoding='utf-8') as f:
                line_num=1
                tasks=[]
                for line in f.readlines():
                    line=line.rstrip()
                    if not line:
                        line_num+=1
                        continue
                    try:
                        task=json.loads(line)
                    except json.JSONDecodeError as e:
                        raise ValueError(f"Неверный JSON на строке {line_num}: {e}")

                    if not isinstance(task,dict) or 'id' not in task or 'payload' not in task:
                        raise KeyError(f"'id' или 'payload' отсутсвуют в строке {line_num}")
                    tasks.append(Task(id=task['id'],payload=task['payload']))
                    line_num+=1
            return tasks
        except FileNotFoundError:
            raise FileNotFoundError(f"файл {self.filename} не найден")

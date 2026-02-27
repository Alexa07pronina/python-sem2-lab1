from dataclasses import dataclass
from typing import Any

@dataclass(slots=True)
class Task:
    """Модель задачи"""
    id:str
    payload: dict[str,Any]

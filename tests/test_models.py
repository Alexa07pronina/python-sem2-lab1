from src.models import Task

def test_task_creat():
    task = Task(id="1223",payload={"key1":"value1","key2":"value2","key3":"value3"})
    assert task.id == "1223"
    assert task.payload == {"key1":"value1","key2":"value2","key3":"value3"}
    assert isinstance(task, Task)
    assert isinstance(task.id,str)
    assert isinstance(task.payload,dict)

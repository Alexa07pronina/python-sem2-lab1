from src.source.fake_api_source import FakeApiSource
from src.models import Task

def test_fake_api_source():
    """Тест источника API"""
    source = FakeApiSource("http://example2.com")
    assert source.get_tasks() == [
            Task(id="11",payload={"status": "ok"}),
            Task(id="22",payload={"status": "ok"}),
            Task(id="33",payload={"status": "error", "error": 500})
        ]

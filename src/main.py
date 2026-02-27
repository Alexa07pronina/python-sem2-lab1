from src.loader import fetch_tasks
from src.source.file_source import FileSource
from src.source.generate_source import GeneratorSource
from src.source.fake_api_source import FakeApiSource
from pathlib import Path

def main() -> None:
    """Точка входа"""
    project_root = Path(__file__).parent.parent
    file_path = project_root/"file_source.txt"
    list_tasks1 = fetch_tasks(FileSource(file_path))
    list_tasks2 = fetch_tasks(GeneratorSource(2,seed=1))
    list_tasks3 = fetch_tasks(FakeApiSource("http://example.com"))
    print(f"{list_tasks1}\n{list_tasks2}\n{list_tasks3}")

if __name__ == "__main__":
    main()

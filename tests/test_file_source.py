from src.source.file_source import FileSource
import pytest
from pathlib import Path

currendir = Path(__file__).parent.parent.parent

def test_file_not_found():
    source = FileSource("aaa.txt")
    with pytest.raises(FileNotFoundError):
        source.get_tasks()

def test_file_source_missing_keys():
    filepath=Path(f"{currendir}//bad_test.txt")
    filepath.write_text('{"id": "1"}\n{"payload": {}}')
    source = FileSource(filepath)
    with pytest.raises(KeyError):
        source.get_tasks()
def test_file_source_invalid_json():
    filepath = Path(f"{currendir}//bad_test.txt")
    filepath.write_text('{"id": "1",""}')
    source = FileSource(filepath)
    with pytest.raises(ValueError):
        source.get_tasks()

def test_file_source_empty_file():
    filepath = Path(f"{currendir}//empty.txt")
    filepath.write_text("")
    source = FileSource(str(filepath))
    assert source.get_tasks() == []
def test_file_source_correct():
    filepath = Path(f"{currendir}//test.txt")
    filepath.write_text('{"id": "1","payload": {"a":"b"} }\n\n{"id": "2","payload": {"b":"c"} }')
    source = FileSource(str(filepath))
    assert len(source.get_tasks())==2

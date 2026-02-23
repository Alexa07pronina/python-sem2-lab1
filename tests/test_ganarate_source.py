from src.source.generate_source import GeneratorSource


def test_generate_source():
    source = GeneratorSource(5)
    assert len(source.get_tasks())==5
    assert 111111<=int(source.get_tasks()[0].id)<10000000

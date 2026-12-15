"""Тесты последовательного конвейера обработки текста."""

from textcli.pipeline import TextProcessor

def test_pipeline_processes_text():
    """Проверяет обработку текста одной функцией."""
    processor = TextProcessor()
    processor.add(str.upper)

    assert processor.process("привет") == "ПРИВЕТ"

def test_pipeline_applies_transformers_in_order():
    """Проверяет последовательное применение преобразований."""
    processor = TextProcessor([
        lambda text: text + " мир",
        str.upper,
    ])

    assert processor.process("привет") == "ПРИВЕТ МИР"

def test_pipeline_length():
    """Проверяет количество функций в конвейере."""
    processor = TextProcessor([
        str.upper,
        str.lower,
    ])

    assert len(processor) == 2

def test_pipeline_iteration():
    """Проверяет возможность перебора функций конвейера."""
    first = str.upper
    second = str.lower
    processor = TextProcessor([first, second])

    assert list(processor) == [first, second]

def test_pipeline_add_increases_length():
    """Проверяет увеличение длины после добавления функции."""
    processor = TextProcessor()
    processor.add(str.upper)

    assert len(processor) == 1
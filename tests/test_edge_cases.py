"""Тесты граничных случаев и обработки исключений."""

import pytest

from textcli.analyzers import TextAnalyzer
from textcli.pipeline import TextProcessor
from textcli.factories.transformers import (
    create_replacer,
    create_prefix_adder,
    create_word_filter,
    create_pipeline,
)

# Граничные случаи фабрик

def test_replacer_with_empty_search_string():
    replace = create_replacer("", "-")
    assert replace("abc") == "-a-b-c-"

def test_prefix_adder_preserves_empty_lines():
    add_prefix = create_prefix_adder("# ")
    assert add_prefix("first\n\nsecond\n") == "# first\n\n# second\n"

def test_word_filter_removes_all_words():
    filter_words = create_word_filter(10)
    assert filter_words("кот пёс дом") == ""

def test_word_filter_keeps_word_at_boundary():
    filter_words = create_word_filter(3)
    assert filter_words("кот") == "кот"

def test_pipeline_with_empty_function_list():
    pipeline = create_pipeline([])
    assert pipeline("Привет") == "Привет"

def test_pipeline_rejects_non_string():
    pipeline = create_pipeline([])
    with pytest.raises(TypeError):
        pipeline(123)

def test_word_filter_rejects_negative_length():
    with pytest.raises(ValueError):
        create_word_filter(-1)

# Граничные случаи TextAnalyzer

def test_analyzer_with_empty_text():
    analyzer = TextAnalyzer("")
    assert len(analyzer) == 0
    assert analyzer.statistics() == {
        "characters": 0,
        "words": 0,
        "lines": 0,
        "unique_words": 0,
    }

def test_analyzer_rejects_non_string_data():
    with pytest.raises(TypeError):
        TextAnalyzer(123)

def test_analyzer_rejects_non_callable_transformer():
    analyzer = TextAnalyzer("Привет")
    with pytest.raises(TypeError):
        analyzer("не функция")

def test_analyzer_rejects_non_string_result():
    analyzer = TextAnalyzer("Привет")

    def invalid_transformer(text):
        return 123

    with pytest.raises(TypeError):
        analyzer(invalid_transformer)

# Граничные случаи TextProcessor

def test_text_processor_rejects_non_list():
    with pytest.raises(TypeError):
        TextProcessor("не список")

def test_text_processor_rejects_non_callable_transformer():
    with pytest.raises(TypeError):
        TextProcessor([123])

def test_text_processor_add_rejects_non_callable():
    processor = TextProcessor()

    with pytest.raises(TypeError):
        processor.add(123)

def test_text_processor_rejects_non_string_result():
    processor = TextProcessor([lambda text: 123])

    with pytest.raises(TypeError):
        processor.process("Привет")

def test_text_processor_rejects_non_string_input():
    processor = TextProcessor()

    with pytest.raises(TypeError):
        processor.process(123)

def test_replacer_rejects_non_string_arguments():
    with pytest.raises(TypeError):
        create_replacer(123, "новый")

    with pytest.raises(TypeError):
        create_replacer("старый", 123)

def test_replacer_rejects_non_string_input():
    replace = create_replacer("старый", "новый")

    with pytest.raises(TypeError):
        replace(123)

def test_prefix_adder_rejects_non_string_prefix():
    with pytest.raises(TypeError):
        create_prefix_adder(123)

def test_prefix_adder_rejects_non_string_input():
    add_prefix = create_prefix_adder("> ")

    with pytest.raises(TypeError):
        add_prefix(123)

def test_word_filter_rejects_invalid_min_length():
    with pytest.raises(TypeError):
        create_word_filter("три")

    with pytest.raises(TypeError):
        create_word_filter(True)

def test_word_filter_rejects_non_string_input():
    filter_words = create_word_filter(3)

    with pytest.raises(TypeError):
        filter_words(123)

def test_create_pipeline_rejects_non_list():
    with pytest.raises(TypeError):
        create_pipeline("не список")

def test_create_pipeline_rejects_non_callable_items():
    with pytest.raises(TypeError):
        create_pipeline([123])
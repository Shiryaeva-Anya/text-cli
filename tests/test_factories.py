"""Тесты фабрик преобразования текста."""

import pytest

from textcli.factories.transformers import (
    create_replacer,
    create_prefix_adder,
    create_word_filter,
    create_pipeline,
)

@pytest.fixture
def sample_text():
    """Исходный текст для тестов."""
    return "старый город\nкот собака машина"

@pytest.mark.parametrize(
    "text, expected",
    [
        ("старый город", "новый город"),
        ("старый старый", "новый новый"),
        ("город без замены", "город без замены"),
    ],
)
def test_replacer_replaces_text(text, expected):
    """Проверяет обычную работу фабрики замены."""
    replace = create_replacer("старый", "новый")

    assert replace(text) == expected

def test_replacer_handles_empty_text():
    """Проверяет замену в пустой строке."""
    replace = create_replacer("старый", "новый")

    assert replace("") == ""

def test_prefix_adder_adds_prefix(sample_text):
    """Проверяет добавление префикса к строкам."""
    add_prefix = create_prefix_adder("> ")

    assert add_prefix(sample_text) == (
        "> старый город\n> кот собака машина"
    )

def test_prefix_adder_handles_empty_text():
    """Проверяет работу с пустой строкой."""
    add_prefix = create_prefix_adder("> ")

    assert add_prefix("") == ""

def test_word_filter_removes_short_words():
    """Проверяет удаление слов короче заданной длины."""
    filter_words = create_word_filter(4)

    assert filter_words("кот собака машина") == "собака машина"

def test_word_filter_keeps_word_at_minimum_length():
    """Проверяет граничное значение длины слова."""
    filter_words = create_word_filter(4)

    assert filter_words("дом лиса") == "лиса"

def test_word_filter_handles_empty_text():
    """Проверяет фильтрацию пустой строки."""
    filter_words = create_word_filter(4)

    assert filter_words("") == ""

def test_factories_work_independently():
    """Проверяет независимость фабрик с разными параметрами."""
    replace_old = create_replacer("старый", "новый")
    replace_cat = create_replacer("кот", "пёс")

    assert replace_old("старый кот") == "новый кот"
    assert replace_cat("старый кот") == "старый пёс"

def test_pipeline_applies_functions_in_correct_order():
    """Проверяет порядок применения функций в конвейере."""
    pipeline = create_pipeline([
        create_replacer("a", "bb"),
        create_replacer("bb", "c"),
    ])

    assert pipeline("a") == "c"

def test_pipeline_with_empty_function_list():
    """Проверяет конвейер без преобразований."""
    pipeline = create_pipeline([])

    assert pipeline("Привет") == "Привет"
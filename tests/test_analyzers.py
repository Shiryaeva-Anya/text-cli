"""Тесты класса TextAnalyzer."""

from textcli.analyzers import TextAnalyzer

def test_analyzer_creation_and_length():
    """Проверяет создание анализатора и длину текста."""
    analyzer = TextAnalyzer("Привет мир")

    assert analyzer.data == "Привет мир"
    assert len(analyzer) == 10

def test_analyzer_call_applies_transformer_and_updates_history():
    """Проверяет преобразование текста и запись его названия в историю."""
    analyzer = TextAnalyzer("Привет мир")

    def make_upper(text):
        return text.upper()

    result = analyzer(make_upper)

    assert result == "ПРИВЕТ МИР"
    assert analyzer.data == "ПРИВЕТ МИР"
    assert analyzer.history() == ["make_upper"]

def test_analyzer_history_tracks_multiple_transformers():
    """Проверяет историю нескольких преобразований."""
    analyzer = TextAnalyzer("привет")

    def make_upper(text):
        return text.upper()

    def add_mark(text):
        return text + "!"

    analyzer(make_upper)
    analyzer(add_mark)

    assert analyzer.history() == ["make_upper", "add_mark"]

def test_analyzer_string_representation():
    """Проверяет строковое представление анализатора."""
    analyzer = TextAnalyzer("Привет мир")

    assert str(analyzer) == "TextAnalyzer('Привет мир')"

def test_analyzer_statistics():
    """Проверяет статистику текста."""
    analyzer = TextAnalyzer("Привет мир")
    stats = analyzer.statistics()

    assert stats["words"] == 2
    assert stats["characters"] == 10
    assert stats["lines"] == 1
    assert stats["unique_words"] == 2
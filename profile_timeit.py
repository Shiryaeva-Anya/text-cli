"""Измерение времени выполнения операций Text CLI."""

import timeit

from textcli import TextAnalyzer, TextProcessor
from textcli.factories import (
    create_prefix_adder,
    create_replacer,
    create_word_filter,
)

def main():
    """Измеряет время выполнения основных операций."""

    with open("data/input.txt", encoding="utf-8") as file:
        text = file.read()

    analyzer = TextAnalyzer(text)

    replacer = create_replacer("старый", "новый")
    prefix_adder = create_prefix_adder("» ")
    word_filter = create_word_filter(3)

    processor = TextProcessor([
        replacer,
        prefix_adder,
        word_filter,
    ])

    tests = {
        "statistics": analyzer.statistics,
        "replace": lambda: replacer(text),
        "prefix": lambda: prefix_adder(text),
        "word_filter": lambda: word_filter(text),
        "process": lambda: processor.process(text),
    }

    print("Результаты профилирования timeit")
    print("-" * 50)

    for name, function in tests.items():
        elapsed = timeit.timeit(function, number=100)

        print(
            f"{name}: {elapsed:.6f} секунд "
            f"(100 повторений)"
        )

if __name__ == "__main__":
    main()
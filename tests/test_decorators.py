"""Тесты вспомогательных декораторов."""

import logging

import pytest

from textcli.decorators.tools import log_calls, count_calls, retry

def test_log_calls(caplog):
    """Проверяет запись вызова функции в журнал."""

    @log_calls
    def greet():
        return "Привет"

    with caplog.at_level(logging.DEBUG, logger="textcli"):
        result = greet()

    assert result == "Привет"
    assert "Вызвана функция: greet" in caplog.text

def test_count_calls():
    """Проверяет увеличение счётчика вызовов."""

    @count_calls
    def add(a, b):
        return a + b

    assert add.calls == 0
    assert add(2, 3) == 5
    assert add(4, 6) == 10
    assert add.calls == 2

def test_count_calls_are_independent():
    """Проверяет независимость счётчиков разных функций."""

    @count_calls
    def first():
        return "первая"

    @count_calls
    def second():
        return "вторая"

    first()
    first()
    second()

    assert first.calls == 2
    assert second.calls == 1

def test_retry_succeeds_after_failures():
    """Проверяет успешное выполнение после нескольких ошибок."""

    attempts = {"count": 0}

    @retry(times=3, delay=0)
    def unstable_function():
        attempts["count"] += 1

        if attempts["count"] < 3:
            raise ValueError("Временная ошибка")

        return "Успех"

    assert unstable_function() == "Успех"
    assert attempts["count"] == 3

def test_retry_raises_after_all_attempts():
    """Проверяет передачу исключения после всех попыток."""

    attempts = {"count": 0}

    @retry(times=3, delay=0)
    def failing_function():
        attempts["count"] += 1
        raise ValueError("Постоянная ошибка")

    with pytest.raises(ValueError, match="Постоянная ошибка"):
        failing_function()

    assert attempts["count"] == 3

def test_decorators_preserve_function_metadata():
    """Проверяет сохранение имени и документации функции."""

    @log_calls
    def logged_function():
        """Документация тестовой функции."""
        return True

    @count_calls
    def counted_function():
        """Документация функции со счётчиком."""
        return True

    times=2
    def retried_function():
        """Документация функции с повтором."""
        return True

    assert logged_function.__name__ == "logged_function"
    assert logged_function.__doc__ == "Документация тестовой функции."

    assert counted_function.__name__ == "counted_function"
    assert counted_function.__doc__ == "Документация функции со счётчиком."

    assert retried_function.__name__ == "retried_function"
    assert retried_function.__doc__ == "Документация функции с повтором."
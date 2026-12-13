"""Профилирование режимов Text CLI с помощью cProfile."""

import cProfile
import pstats
from pathlib import Path

from main import main as run_app

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "data" / "input.txt"
OUTPUT_FILE = BASE_DIR / "data" / "profile_output.txt"

def profile_mode(mode: str) -> None:
    """Профилирует указанный режим приложения."""

    profiler = cProfile.Profile()

    arguments = [
        "-i", str(INPUT_FILE),
        "--mode", mode,
        "-o", str(OUTPUT_FILE),
    ]

    if mode == "process":
        arguments.extend([
            "--replace", "старый", "новый",
            "--prefix", "» ",
            "--min-length", "3",
        ])

    run_app(arguments)

    profile = cProfile.Profile()
    profiler.runcall(run_app, arguments)

    profile_file = BASE_DIR / f"profile_{mode}.prof"
    report_file = BASE_DIR / f"profile_{mode}.txt"

    profiler.dump_stats(str(profile_file))

    with open(report_file, "w", encoding="utf-8") as file:
        stats = pstats.Stats(profiler, stream=file)
        stats.strip_dirs()
        stats.sort_stats("cumulative")
        stats.print_stats(5)

    print(f"\nРежим {mode}:")
    print(f"Профиль сохранён: {profile_file.name}")
    print(f"Отчёт сохранён: {report_file.name}")

def main() -> None:
    """Запускает профилирование трёх режимов."""

    if not INPUT_FILE.is_file():
        raise FileNotFoundError(
            f"Входной файл не найден: {INPUT_FILE}"
        )

    for mode in ("process", "analyze", "stats"):
        profile_mode(mode)

if __name__ == "__main__":
    main()
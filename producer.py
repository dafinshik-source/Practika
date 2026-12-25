"""Постановщик: пишет задания в tasks.txt (по одному на строку). C++ не запускает."""
from pathlib import Path

tasks = ["add 2 3", "sub 10 4", "mul 6 7", "div 20 8", "div 5 0", "add -4 1.5"]
here = Path(__file__).parent
(here / "tasks.txt").write_text("\n".join(tasks) + "\n", encoding="utf-8")
(here / "answers.txt").unlink(missing_ok=True)  # ответы прошлого запуска
print("Записано заданий:", len(tasks))

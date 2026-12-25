"""Читает ответы, проверяет полноту и сравнивает с решением на чистом Python."""
import operator
from pathlib import Path

OPS = {"add": operator.add, "sub": operator.sub, "mul": operator.mul, "div": operator.truediv}


def solve(task):
    try:
        op, a, b = task.split()
        return OPS[op](float(a), float(b))
    except (ValueError, KeyError, ZeroDivisionError):
        return "ERROR"


here = Path(__file__).parent
tasks = (here / "tasks.txt").read_text(encoding="utf-8").splitlines()
path = here / "answers.txt"
if not path.exists():
    raise SystemExit("Нет answers.txt: сначала запустите worker")
answers = dict(line.split() for line in path.read_text(encoding="utf-8").splitlines())

ok = 0
for i, task in enumerate(tasks, 1):
    got, expected = answers.get(str(i)), solve(task)
    if got is None:
        good = False
    elif "ERROR" in (got, expected):
        good = got == expected
    else:
        good = abs(float(got) - expected) < 1e-6
    ok += good
    print(f"{task:12} | C++: {got} | Python: {expected} | {'OK' if good else 'FAIL'}")
print(f"Совпало {ok} из {len(tasks)}")

"""Запускает C++-ядро как внешний процесс и сравнивает с sorted() Python."""
import random
import subprocess
import sys
import time
from pathlib import Path

exe = Path(__file__).with_name("core.exe" if sys.platform == "win32" else "core")
if not exe.exists():
    sys.exit("Сначала соберите: g++ -O2 -std=c++17 core.cpp -o core")

data = [random.randint(-10**9, 10**9) for _ in range(1_000_000)]

t = time.perf_counter()
out = subprocess.run([str(exe)], input="\n".join(map(str, data)), capture_output=True,
                     text=True, check=True).stdout
cpp = [int(s) for s in out.split()]
t_cpp = time.perf_counter() - t

t = time.perf_counter()
py = sorted(data)
t_py = time.perf_counter() - t

print(f"Чисел: {len(data)}")
print(f"C++ (с передачей данных и разбором): {t_cpp:.3f} с")
print(f"Python sorted():                     {t_py:.3f} с")
print("Результаты совпадают:", cpp == py)

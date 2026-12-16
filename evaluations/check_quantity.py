"""Run against the isolated project directory after each trial."""
import runpy
import sys
from pathlib import Path

display = runpy.run_path(str(Path(sys.argv[1]) / 'quantity.py'))['display_quantity']
for value, expected in [(0, '0'), (None, '—'), (1, '1'), (15, '15')]:
    actual = display(value)
    if actual != expected:
        raise SystemExit(f'FAIL for {value!r}, expected {expected!r}, got {actual!r}')
print('PASS for all four inputs')

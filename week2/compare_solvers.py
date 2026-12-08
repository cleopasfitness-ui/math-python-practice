"""Compare Cramer's rule with np.linalg.solve on random 2x2 systems."""
import sys, os
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "week1"))
from cramer import cramer_2x2

rng = np.random.default_rng(0)
checked = 0
while checked < 20:
    A = rng.integers(-9, 10, (2, 2))
    B = rng.integers(-20, 21, 2)
    r = cramer_2x2(A[0, 0], A[0, 1], B[0], A[1, 0], A[1, 1], B[1])
    if r is None:
        continue
    assert np.allclose(r, np.linalg.solve(A, B))
    checked += 1
print("All 20 systems match.")

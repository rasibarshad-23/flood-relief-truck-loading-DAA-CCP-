


## Brute Force Algorithm

ReliefOps includes Brute Force as an exact baseline for small test instances.
It explores possible item selections and returns the maximum-value feasible
combination. Because its time complexity is exponential, it is intentionally
restricted to small inputs in the application and benchmark suite.

- **Greedy:** fast heuristic based on value-to-weight ratio; may not be optimal.
- **Dynamic Programming:** exact 0/1 knapsack solution with pseudo-polynomial
  complexity based on item count and truck capacity.
- **Brute Force:** exact exhaustive baseline with exponential time complexity,
  suitable only for small item counts.

The benchmark suite compares all three algorithms on small input sizes
(8, 12, and 16 by default). For larger sizes, only Greedy and Dynamic
Programming are benchmarked. This avoids misleading or impractically long
Brute Force runs. Best, average, and stress-order datasets are included;
the stress-order arrangement is a benchmark input pattern, not a formal
worst-case proof.

Run:

```powershell
.\venv\Scripts\python.exe analysis/benchmark.py
.\venv\Scripts\python.exe analysis/visualization.py
```

The generated CSV and graphs are saved under `data/results/` and `assets/`.

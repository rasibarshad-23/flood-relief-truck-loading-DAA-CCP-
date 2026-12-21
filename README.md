# ReliefOps – Flood Relief Truck Loading Optimization

<p align="center">
  <strong>Optimize. Load. Deliver Relief.</strong><br />
  An algorithm-based solution for loading emergency relief supplies during floods.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Framework-Streamlit-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit" />
  <img src="https://img.shields.io/badge/Algorithms-Greedy%20%7C%20DP%20%7C%20Brute%20Force-2563EB" alt="Algorithms" />
  <img src="https://img.shields.io/badge/Data-Pandas-150458?logo=pandas" alt="Pandas" />
  <img src="https://img.shields.io/badge/Testing-Pytest-0A9EDC?logo=pytest" alt="Pytest" />
</p>

---

## Overview

**ReliefOps** is a Design and Analysis of Algorithms (DAA) semester project. Relief trucks have limited carrying capacity, so the app selects the supplies that give the highest relief value within the weight limit.

It implements and compares three approaches:

- **Greedy:** selects supplies by value-to-weight ratio.
- **Dynamic Programming:** finds an optimal selection using 0/1 Knapsack.
- **Brute Force:** checks every combination to verify the optimal value on small inputs.

---

## Features

| Module | Features |
|---|---|
| Dashboard | Relief statistics, truck capacity and selected supplies |
| Relief Inventory | Add, edit, remove and restore supplies |
| Truck Configuration | Set the maximum carrying capacity |
| Algorithm Results | Compare selected items, weight, value and operation counts |
| Correctness Check | Brute Force vs Dynamic Programming, for up to 16 items |
| Performance Analytics | Benchmark filters, charts and CSV download |
| Testing | Automated tests with Pytest |

---

## Problem Formulation

This is the **0/1 Knapsack Problem**. Each item has a weight and a value, and is either loaded or left behind.

Maximize:

$$
\sum_{i=1}^{n} v_i x_i
$$

Subject to:

$$
\sum_{i=1}^{n} w_i x_i \leq W, \quad x_i \in \{0, 1\}
$$

Here $n$ is the number of items, $v_i$ and $w_i$ are the value and weight of item $i$, $W$ is the truck capacity, and $x_i = 1$ if item $i$ is selected.

---

## Algorithms

| Algorithm | Method | Time Complexity | Solution |
|---|---|---|---|
| Greedy | Sorts by value/weight and takes what fits | $O(n \log n)$ | Heuristic |
| Dynamic Programming | Evaluates item and capacity states | $O(nW)$ | Optimal |
| Brute Force | Tries every include/exclude choice | $O(2^n)$ | Optimal |

### Why Dynamic Programming is the selected solution

For each item, DP considers both including and excluding it:

$$
DP[i][c] = \max(DP[i-1][c], v_i + DP[i-1][c-w_i])
$$

when $w_i \le c$, otherwise $DP[i][c] = DP[i-1][c]$. The selected items are then traced back through the table.

The $O(nW)$ running time is pseudo-polynomial because it depends on the numeric capacity $W$. The table uses $O(nW)$ space. Greedy is faster for large inputs but can miss the optimal answer. Brute Force grows exponentially, so it is used only to validate small inputs.

---

## Architecture

```text
User
  |
ReliefOps Dashboard (Streamlit)
  |
Relief Inventory + Truck Capacity
  |
Algorithm Engine: Greedy | Dynamic Programming | Brute Force
  |
Algorithm Results

Benchmark script -> CSV and graphs -> Performance Analytics
```

---

## Repository Structure

```text
flood-relief-truck-loading-DAA-CCP-/
├── .streamlit/
│   └── config.toml
├── algorithms/
│   ├── greedy.py
│   ├── dynamic_programming.py
│   └── brute_force.py
├── analysis/
│   ├── benchmark.py
│   ├── validation.py
│   └── visualization.py
├── assets/
├── data/
│   ├── sample/
│   └── results/
│       └── benchmark_results.csv
├── tests/
├── utils/
├── app.py
├── requirements.txt
└── README.md
```

---

## Technologies Used

| Technology | Responsibility |
|---|---|
| Python | Application and algorithms |
| Streamlit | Interactive web interface |
| Pandas | Data handling |
| Matplotlib | Performance graphs |
| OR-Tools | Optimization-related tooling, where used |
| Pytest | Automated testing |

---

## Setup and Installation

You need Python 3, pip, Git and a web browser.

```bash
git clone https://github.com/rasibarshad-23/flood-relief-truck-loading-DAA-CCP-.git
cd flood-relief-truck-loading-DAA-CCP-
python -m venv venv
```

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**macOS / Linux:**

```bash
source venv/bin/activate
pip install -r requirements.txt
```

---

## Execution

```bash
streamlit run app.py
```

On Windows, without activating the virtual environment:

```powershell
.\venv\Scripts\streamlit.exe run app.py
```

---

## Using the Application

- **Dashboard:** overview of the inventory and truck load.
- **Relief Inventory:** add or remove supplies, or edit names, weights and values and select **Save Changes**. Changes last for the current browser session only.
- **Algorithm Results:** compare the algorithms and see the correctness check.
- **Performance Analytics:** explore benchmark results and download the CSV.

---

## Performance Analysis

```bash
python -m analysis.benchmark
python -m analysis.visualization
```

The benchmark uses $n = 100, 1000, 10000$ with fixed capacity $W = 100$, and records the median of three timed runs. It tests three input orders:

- Ratio-sorted (best case for the sorting stage)
- Randomized (average-style)
- Alternating high and low ratios (an empirical stress order, not a proven worst case)

Results are saved in `data/results/benchmark_results.csv`, including algorithm, input order, input size, capacity, execution time, operation count, selected weight and value. Timings vary with the machine and system load.

---

## Testing

```bash
pytest -v
```

`analysis/validation.py` generates reproducible random instances and checks that Dynamic Programming and Brute Force return the same optimal value. Tests cover empty input, zero capacity, a single item, invalid weights and values, and a case where Greedy is suboptimal.

---

## Academic Project

<p align="center">
  <strong>Design and Analysis of Algorithms (DAA)</strong><br />
  NASTP Institute of Information Technology (NIIT)<br /><br />
  <sub>ReliefOps: Optimizing Relief. Supporting Communities.</sub>
</p>
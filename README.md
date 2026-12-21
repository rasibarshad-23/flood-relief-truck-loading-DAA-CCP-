# ReliefOps – Flood Relief Truck Loading Optimization

<p align="center">
  <strong>Optimize. Load. Deliver Relief.</strong>
  <br />
  An algorithm-based solution for optimizing emergency relief supply distribution during flood situations.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Framework-Streamlit-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit" />
  <img src="https://img.shields.io/badge/Algorithms-Greedy%20%7C%20Dynamic%20Programming-2563EB" alt="Algorithms" />
  <img src="https://img.shields.io/badge/Data-Pandas-150458?logo=pandas" alt="Pandas" />
  <img src="https://img.shields.io/badge/Testing-Pytest-0A9EDC?logo=pytest" alt="Pytest" />
</p>

---

## Overview

**ReliefOps** is a Design and Analysis of Algorithms (DAA) semester project developed to address the problem of distributing essential relief supplies during flood emergencies.

During emergency situations, relief trucks have limited carrying capacity. Selecting the right combination of supplies is important to maximize the overall relief value while staying within the available weight limit.

This project implements and compares two algorithmic approaches:

- **Greedy Algorithm:** Selects supplies based on their value-to-weight ratio.
- **Dynamic Programming:** Uses the 0/1 Knapsack approach to calculate an optimal selection of supplies.

The application provides an interactive dashboard for managing inventory, configuring truck capacity, comparing algorithm results, and analyzing performance.

---

## Contents

- [Features](#features)
- [Problem Formulation](#problem-formulation)
- [Algorithms](#algorithms)
- [Architecture](#architecture)
- [Repository Structure](#repository-structure)
- [Technologies Used](#technologies-used)
- [Prerequisites](#prerequisites)
- [Setup and Installation](#setup-and-installation)
- [Execution](#execution)
- [Application Modules](#application-modules)
- [Performance Analysis](#performance-analysis)
- [Testing](#testing)
- [Important Notes](#important-notes)
- [Academic Project](#academic-project)

---

## Features

| Module | Features |
|---|---|
| Dashboard | Relief statistics, truck capacity, selected supplies and algorithm overview |
| Relief Inventory | Add, remove and restore default relief supplies |
| Truck Configuration | Set maximum truck carrying capacity |
| Greedy Algorithm | Select supplies using value-to-weight ratio |
| Dynamic Programming | Calculate an optimal 0/1 Knapsack solution |
| Algorithm Comparison | Compare selected items, total weight and total value |
| Performance Analytics | Analyze execution time and operation counts |
| Benchmark Visualization | Graphical comparison of algorithm performance |
| Data Management | Benchmark data stored in CSV format |
| Testing | Automated tests using Pytest |

---

## Problem Formulation

The project is based on the **0/1 Knapsack Problem**.

Each relief item has:

- A weight
- A value representing its relief priority or benefit

The objective is to select a combination of items that maximizes total value without exceeding the truck's maximum capacity.

### Mathematical Formulation

Maximize:

\[
\sum_{i=1}^{n} v_i x_i
\]

Subject to:

\[
\sum_{i=1}^{n} w_i x_i \leq W
\]

Where:

- \(n\) = Total number of items
- \(v_i\) = Value of item \(i\)
- \(w_i\) = Weight of item \(i\)
- \(W\) = Maximum truck capacity
- \(x_i\) = 1 if an item is selected, otherwise 0

The project compares two approaches to this optimization problem.

---

## Algorithms

### 1. Greedy Algorithm

The Greedy algorithm calculates the value-to-weight ratio of each relief item:

\[
Ratio = \frac{Value}{Weight}
\]

Items are sorted in descending order of this ratio. The algorithm then selects items while the remaining truck capacity allows.

**Time Complexity:** \(O(n \log n)\)

**Approach:**
1. Calculate the value-to-weight ratio of each item.
2. Sort items by their ratios.
3. Select items while capacity permits.
4. Calculate the total selected weight and value.

**Note:** Greedy provides a heuristic solution and does not guarantee the globally optimal solution for every 0/1 Knapsack instance.

### 2. Dynamic Programming

Dynamic Programming implements the 0/1 Knapsack algorithm to determine the maximum achievable value within the truck's capacity.

It considers the decision of including or excluding each item.

**Time Complexity:** \(O(nW)\)

**Approach:**
1. Initialize a dynamic programming table.
2. Evaluate the inclusion and exclusion of each item.
3. Calculate the maximum achievable value for each capacity.
4. Trace back the selected items.

**Advantage:** It guarantees an optimal solution for the standard 0/1 Knapsack problem.

### Complexity Comparison

| Algorithm | Time Complexity | Solution |
|---|---|---|
| Greedy | \(O(n \log n)\) | Heuristic |
| Dynamic Programming | \(O(nW)\) | Optimal |

Where \(n\) represents the number of items and \(W\) represents the truck capacity.

---

## Architecture

The application follows a modular architecture in which the Streamlit interface communicates with separate algorithm implementations.

```text
             User
               |
               v
       ReliefOps Dashboard
          (Streamlit)
               |
       +-------+--------+
       |                |
       v                v
  Relief Inventory   Truck Capacity
       |                |
       +-------+--------+
               |
               v
        Algorithm Engine
               |
       +-------+--------+
       |                |
       v                v
     Greedy       Dynamic Programming
       |                |
       +-------+--------+
               |
               v
       Algorithm Results
               |
               v
       Performance Analytics
               |
       +-------+--------+
       |                |
       v                v
    CSV Data         Graphs
```

---

## Repository Structure

```text
flood-relief-truck-loading-DAA-CCP-/
│
├── algorithms/
│   ├── greedy.py
│   └── dynamic_programming.py
│
├── analysis/
│
├── assets/
│   ├── execution_time.png
│   ├── operation_counts.png
│   ├── solution_value.png
│   └── test screenshots
│
├── data/
│   ├── sample/
│   └── results/
│       └── benchmark_results.csv
│
├── tests/
│
├── utils/
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Technologies Used

| Technology | Responsibility |
|---|---|
| Python | Core application and algorithm implementation |
| Streamlit | Interactive web application |
| Pandas | Data handling and benchmark analysis |
| Matplotlib | Performance graphs and visualization |
| OR-Tools | Optimization-related tooling, where used |
| Pytest | Automated testing |

---

## Prerequisites

Before running the application, make sure you have:

- Python 3.x
- pip
- Git
- A modern web browser

### Verify Python Installation

```bash
python --version
```

### Verify pip Installation

```bash
pip --version
```

---

## Setup and Installation

### 1. Clone the Repository

```bash
git clone https://github.com/rasibarshad-23/flood-relief-truck-loading-DAA-CCP-.git
```

### 2. Navigate to the Project Directory

```bash
cd flood-relief-truck-loading-DAA-CCP-
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Execution

### Run the Application

```bash
streamlit run app.py
```

The application will open in your default browser.

If required, open the local Streamlit URL displayed in the terminal.

---

## Application Modules

### Dashboard

Provides an overview of relief inventory, truck capacity, selected supplies, and algorithm information.

### Relief Inventory

Allows users to:

- Add new relief supplies.
- Remove existing supplies.
- View inventory information.
- Restore default inventory.

### Algorithm Results

Displays the results of both algorithms, including selected items, total weight, total value, and operation counts.

### Performance Analytics

Provides benchmark-based comparisons through performance metrics, graphs, filters, and downloadable CSV data.

---

## Performance Analysis

The project evaluates both algorithms using benchmark data.

The analytics module focuses on:

| Metric | Description |
|---|---|
| Execution Time | Time taken by an algorithm to execute |
| Operation Count | Number of recorded algorithmic operations |
| Total Weight | Combined weight of selected relief items |
| Total Value | Combined value of selected relief items |

### Benchmark Dataset

Benchmark results are stored in:

```text
data/results/benchmark_results.csv
```

The dataset contains:

- Algorithm name
- Input size
- Execution time
- Operation count
- Total selected weight
- Total selected value

### Performance Graphs

The project includes visual comparisons of:

- Execution time
- Operation counts
- Solution value

These visualizations help demonstrate the practical performance differences between the two approaches.

---

## Testing

The project includes automated tests using Pytest.

### Run All Tests

```bash
pytest -v
```

### Run Tests with Summary

```bash
pytest -q
```

The tests help verify algorithm behavior and application-related functionality.

---

## Important Notes

- The project is developed using Python and Streamlit.
- The Dynamic Programming implementation solves the standard 0/1 Knapsack problem.
- Greedy and Dynamic Programming may produce different selections.
- Dynamic Programming guarantees an optimal solution for the standard problem.
- Benchmark execution times may vary depending on hardware and system load.
- The benchmark CSV should be available for the Performance Analytics module.

---

## Academic Project

<p align="center">
  <strong>Design and Analysis of Algorithms (DAA)</strong>
  <br />
  NASTP Institute of Information Technology (NIIT)
  <br /><br />
  <sub>Flood Relief Truck Loading Optimization</sub>
  <br />
  <sub>Developed as an academic semester project to demonstrate algorithm design, optimization, and performance analysis through a practical emergency relief scenario.</sub>
</p>

---

<p align="center">
  <strong>ReliefOps</strong>
  <br />
  <sub>Optimizing Relief. Supporting Communities.</sub>
</p>

---

## Extended DAA Evaluation and Correctness Validation

ReliefOps includes **Brute Force** as an exact baseline alongside Greedy and Dynamic Programming.

| Approach | Purpose | Time Complexity | Guarantee |
|---|---|---:|---|
| Brute Force | Enumerates include/exclude choices | \(O(2^n)\) | Exact |
| Greedy | Sorts by value-to-weight ratio | \(O(n \log n)\) | Heuristic |
| Dynamic Programming | Evaluates item/capacity states | \(O(nW)\) | Exact |

### Why Dynamic Programming is the selected solution

For 0/1 Knapsack, Dynamic Programming evaluates both choices for each item: include it or exclude it. The recurrence is:

\[
DP[i][c] = \max(DP[i-1][c],\; v_i + DP[i-1][c-w_i])
\]

when \(w_i \le c\), otherwise \(DP[i][c] = DP[i-1][c]\).

It returns an optimal value. Its \(O(nW)\) running time is pseudo-polynomial because it depends on numeric capacity \(W\), not only on the number of items.

Greedy is faster for large inputs but is not guaranteed to be optimal for 0/1 Knapsack. Brute Force is exact but grows exponentially, so it validates small instances rather than benchmarking large datasets.

### Correctness validation

`analysis/validation.py` generates reproducible small random instances and checks that Dynamic Programming and Brute Force return the same optimal value. Automated tests cover empty input, zero capacity, a single item, invalid weights/values, and a counterexample where Greedy is suboptimal.

### Empirical benchmark methodology

Run:

```bash
python -m analysis.benchmark
```

The benchmark measures \(n=100, 1000, 10000\), uses fixed capacity \(W=100\) to control the DP capacity dimension, and records the median of three timed runs. It generates three input orders: ratio-sorted (best for the sorting stage), randomized (average-style), and alternating high/low ratios (stress order intended to disrupt natural sorted runs). The stress order is an empirical test case, not a proof of the formal worst case.

The CSV records algorithm, input order, input size, capacity, median execution time, operation count, selected weight/value, repeat count, and timing statistic. Timings depend on the machine and system load.

Generate updated charts with:

```bash
python -m analysis.visualization
```

### Complexity interpretation

- Greedy: \(O(n \log n)\) time for comparison sorting; recorded comparison count depends on input order and Python's adaptive sorting behavior.
- Dynamic Programming: \(O(nW)\) time and \(O(nW)\) table space in this implementation. At fixed \(W\), measured work grows approximately linearly with \(n\).
- Brute Force: \(O(2^n)\) time in the worst case and \(O(n)\) recursion/selection space. It is deliberately limited to small validation inputs.

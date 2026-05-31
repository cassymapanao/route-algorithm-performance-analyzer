# Route Algorithm Performance Analyzer 🗺️⏱️

A data-driven Python simulation comparing the computational efficiency of pathfinding algorithms (A* vs. Dijkstra) within a weighted grid environment, with performance metrics aggregated in MySQL.

## 🎯 The Objective
To bridge theoretical computer science with data analytics by measuring the real-world execution time and memory footprint (nodes explored) of navigation algorithms. This simulates backend routing logic for applications like campus navigation systems or delivery routing.

## 🛠️ Tech Stack
- **Language:** Python 3.x
- **Libraries:** NetworkX (Graph generation & algorithms)
- **Database:** MySQL (Performance logging & data aggregation)

## 📊 Methodology
1. **Simulation:** Generated a 20x20 weighted grid map to represent physical obstacles and varied terrain.
2. **Execution:** Ran 100 randomized point-to-point navigation requests, racing A* (using the Manhattan Distance heuristic) against Dijkstra's algorithm.
3. **Data Pipeline:** Pushed execution times (in milliseconds) and memory usage (nodes explored) directly into a local MySQL database.
4. **Analysis:** Used SQL aggregation to determine the mathematically superior algorithm based on the generated dataset.

## 🏆 The Results (SQL Analysis)
To extract actionable business intelligence from the raw simulation logs, the following SQL aggregation was used:

```sql
SELECT 
    algorithm_name,
    COUNT(*) as total_runs,
    ROUND(AVG(execution_time_ms), 4) as avg_execution_time_ms,
    ROUND(AVG(memory_nodes_explored), 0) as avg_nodes_explored
FROM 
    performance_logs
GROUP BY 
    algorithm_name
ORDER BY 
    avg_execution_time_ms ASC;

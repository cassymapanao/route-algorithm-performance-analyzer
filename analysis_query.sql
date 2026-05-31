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
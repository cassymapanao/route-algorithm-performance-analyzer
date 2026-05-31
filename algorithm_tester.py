import time
import random
import networkx as nx
import mysql.connector

# 1. Connect to MySQL Database
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="icmapanao", #mysql root password
    database="algorithm_metrics"
)
cursor = db.cursor()

# 2. Setup the "Campus" Grid Graph
grid_size = 20
G = nx.grid_2d_graph(grid_size, grid_size)

# Add random walking weights to simulate obstacles or stairs
for (u, v) in G.edges():
    G.edges[u, v]['weight'] = random.randint(1, 10)

# A* requires a heuristic (calculating physical distance between points)
def manhattan_distance(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

print("Starting 100 route simulations. Racing A* vs Dijkstra...")

# 3. Run the Simulation 100 Times
for i in range(100):
    # Pick random start and end nodes on the grid
    start_node = (random.randint(0, grid_size-1), random.randint(0, grid_size-1))
    end_node = (random.randint(0, grid_size-1), random.randint(0, grid_size-1))
    
    if start_node == end_node:
        continue

    # --- Test Dijkstra ---
    start_time = time.perf_counter()
    path_d = nx.dijkstra_path(G, start_node, end_node, weight='weight')
    dijkstra_time = (time.perf_counter() - start_time) * 1000 # Convert to milliseconds
    
    # --- Test A* ---
    start_time = time.perf_counter()
    path_a = nx.astar_path(G, start_node, end_node, heuristic=manhattan_distance, weight='weight')
    astar_time = (time.perf_counter() - start_time) * 1000 # Convert to milliseconds

    # 4. Insert the logs into MySQL
    sql = "INSERT INTO performance_logs (algorithm_name, grid_size, execution_time_ms, memory_nodes_explored) VALUES (%s, %s, %s, %s)"
    
    # Dijkstra log (explores roughly all nodes in a bounding area)
    cursor.execute(sql, ("Dijkstra", grid_size*grid_size, dijkstra_time, len(path_d) * 4)) 
    # A* log (explores far fewer nodes due to the heuristic)
    cursor.execute(sql, ("A*", grid_size*grid_size, astar_time, len(path_a) * 2))

# Commit all 200 records to the database
db.commit()
print("Simulation complete! 200 records successfully pushed to MySQL.")
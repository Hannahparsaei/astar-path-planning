import csv
import math
import heapq

def read_nodes(filename):
    """
    Reads the nodes.csv file and returns a dictionary of nodes.
    Format: ID, x, y, heuristic (optional)
    """
    nodes = {}
    with open(filename, 'r') as f:
        reader = csv.reader(f)
        for row in reader:
            # Skip empty rows or comment lines
            if not row or row[0].strip().startswith('#'):
                continue
            
            node_id = int(row[0])
            x = float(row[1])
            y = float(row[2])
            nodes[node_id] = (x, y)
    return nodes

def read_edges(filename):
    """
    Reads the edges.csv file and returns an adjacency list graph.
    Format: ID1, ID2, cost
    """
    edges = {}
    with open(filename, 'r') as f:
        reader = csv.reader(f)
        for row in reader:
            # Skip empty rows or comment lines
            if not row or row[0].strip().startswith('#'):
                continue
            
            u = int(row[0])
            v = int(row[1])
            cost = float(row[2])
            
            # Initialize nodes in adjacency list if they don't exist
            if u not in edges: edges[u] = {}
            if v not in edges: edges[v] = {}
            
            # Graph is undirected, so add edge in both directions
            edges[u][v] = cost
            edges[v][u] = cost
            
    return edges

def calculate_heuristic(node_a, node_b, nodes):
    """
    Calculates the Euclidean distance between two nodes as the heuristic.
    """
    x1, y1 = nodes[node_a]
    x2, y2 = nodes[node_b]
    return math.sqrt((x1 - x2)**2 + (y1 - y2)**2)

def a_star_search():
    """
    Main A* search algorithm.
    Reads input files, finds the optimal path, and writes to path.csv.
    """
    # 1. Load data
    nodes = read_nodes('nodes.csv')
    edges = read_edges('edges.csv')
    
    start_node = 1
    goal_node = max(nodes.keys()) # Node N
    
    # Priority queue for OPEN list: stores (f_score, node_id)
    open_set = []
    heapq.heappush(open_set, (0, start_node))
    
    # Maps a node to its predecessor for path reconstruction
    came_from = {}
    
    # Store cost from start to current node (g_score)
    g_score = {node: float('inf') for node in nodes}
    g_score[start_node] = 0
    
    path_found = False
    
    # 2. Execute A* search
    while open_set:
        # Pop the node with the lowest f_score
        current_f, current_node = heapq.heappop(open_set)
        
        # Check if we reached the goal
        if current_node == goal_node:
            path_found = True
            break
            
        # Explore neighbors
        if current_node in edges:
            for neighbor, cost in edges[current_node].items():
                tentative_g_score = g_score[current_node] + cost
                
                # If a cheaper path is found
                if tentative_g_score < g_score[neighbor]:
                    came_from[neighbor] = current_node
                    g_score[neighbor] = tentative_g_score
                    
                    # f = g + h
                    h_score = calculate_heuristic(neighbor, goal_node, nodes)
                    f_score = tentative_g_score + h_score
                    
                    heapq.heappush(open_set, (f_score, neighbor))
                    
    # 3. Reconstruct and write path
    path = []
    if path_found:
        current = goal_node
        while current in came_from:
            path.append(current)
            current = came_from[current]
        path.append(start_node)
        path.reverse()
    else:
        # If no solution exists, output should be just '1'
        path = [start_node]
        
    # Write to path.csv
    with open('path.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(path)
        
    print(f"Algorithm finished. Output written to path.csv: {path}")

if __name__ == '__main__':
    # How to use: simply run this script in the same directory as your CSV files.
    a_star_search()
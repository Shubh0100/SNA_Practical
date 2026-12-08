import networkx as nx
import numpy as np

# Create a sample undirected network
G = nx.Graph()
edges = [('A', 'B'), ('A', 'C'), ('B', 'C'), ('B', 'D'), ('C', 'E'), ('D', 'E'), ('E', 'F')]
G.add_edges_from(edges)

# (i) & (ii) Number of edges and nodes
num_edges = G.number_of_edges()
num_nodes = G.number_of_nodes()

# (iii) Degree of each node
degrees = dict(G.degree())

# (iv) Node(s) with lowest degree
min_deg = min(degrees.values())
lowest_deg_nodes = [node for node, deg in degrees.items() if deg == min_deg]

# (v) Adjacency List
adj_list = {node: list(G.neighbors(node)) for node in G.nodes()}

# (vi) Adjacency Matrix
nodes_sorted = sorted(G.nodes())
adj_matrix = nx.to_numpy_array(G, nodelist=nodes_sorted, dtype=int)

print(f"(i) Number of Edges: {num_edges}")
print(f"(ii) Number of Nodes: {num_nodes}")
print(f"(iii) Degree of each node: {degrees}")
print(f"(iv) Node(s) with lowest degree ({min_deg}): {lowest_deg_nodes}")
print("\n(v) Adjacency List:")
for k, v in adj_list.items():
    print(f"  {k}: {v}")

print(f"\n(vi) Adjacency Matrix (Order: {nodes_sorted}):\n{adj_matrix}")

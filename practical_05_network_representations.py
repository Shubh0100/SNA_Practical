import networkx as nx
import matplotlib.pyplot as plt

# Network 1: Star Network -> Represented as Adjacency Matrix
G_star = nx.star_graph(4)
nodes_1 = list(G_star.nodes())
matrix_1 = nx.to_numpy_array(G_star, nodelist=nodes_1, dtype=int)

print("=== 1. Network as Adjacency Matrix (Star Network) ===")
print(f"Nodes: {nodes_1}\n{matrix_1}\n")

# Network 2: Ring (Cycle) Network -> Represented as Edge List
G_ring = nx.cycle_graph(5)
edge_list_2 = list(G_ring.edges())

print("=== 2. Network as Edge List (Ring Network) ===")
for u, v in edge_list_2:
    print(f"  ({u}) -- ({v})")
print()

# Network 3: Complete Network (K5) -> Represented as Sociogram
G_complete = nx.complete_graph(5)
print("=== 3. Network as Sociogram (Complete Network K5) ===")
plt.figure(figsize=(5, 4))
pos = nx.circular_layout(G_complete)
nx.draw(G_complete, pos, with_labels=True, node_color='#ffd166', node_size=800, font_weight='bold')
plt.title("Sociogram: Complete Graph (K5)")
plt.show()

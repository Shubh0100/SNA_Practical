import networkx as nx
import matplotlib.pyplot as plt

# Build network containing node 'G'
net = nx.Graph()
net.add_edges_from([
    ('A', 'B'), ('B', 'C'), ('C', 'G'), ('G', 'D'),
    ('G', 'E'), ('G', 'F'), ('D', 'E'), ('E', 'H'), ('H', 'I')
])

# (i) Shortest path length from 'A' to 'I'
source, target = 'A', 'I'
path = nx.shortest_path(net, source=source, target=target)
path_len = nx.shortest_path_length(net, source=source, target=target)

# (ii) Density of the graph
density = nx.density(net)

print(f"(i) Shortest path ({source} -> {target}): {path} | Length: {path_len}")
print(f"(ii) Graph Density: {density:.4f}")

# (iii) Extract and draw Egocentric Network of node 'G' (radius=1)
ego_G = nx.ego_graph(net, n='G', radius=1, center=True, undirected=True)

plt.figure(figsize=(6, 5))
pos = nx.spring_layout(ego_G, seed=42)

node_colors = ['#ff6b6b' if node == 'G' else '#4ecdc4' for node in ego_G.nodes()]
node_sizes = [1200 if node == 'G' else 700 for node in ego_G.nodes()]

nx.draw(
    ego_G, pos,
    with_labels=True,
    node_color=node_colors,
    node_size=node_sizes,
    font_weight='bold',
    edge_color='#555555',
    width=2
)
plt.title("Egocentric Network of Node 'G' (Radius = 1)")
plt.show()

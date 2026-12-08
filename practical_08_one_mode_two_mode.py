import networkx as nx
from networkx.algorithms import bipartite
import matplotlib.pyplot as plt

authors = ['A1', 'A2', 'A3', 'A4']
papers = ['P1', 'P2', 'P3']
links = [('A1', 'P1'), ('A2', 'P1'), ('A2', 'P2'), ('A3', 'P2'), ('A3', 'P3'), ('A4', 'P3')]

# 1. Two-Mode Network
two_mode = nx.Graph()
two_mode.add_nodes_from(authors, bipartite=0)
two_mode.add_nodes_from(papers, bipartite=1)
two_mode.add_edges_from(links)

# 2. One-Mode Network
one_mode = bipartite.projected_graph(two_mode, authors)

print("Two-Mode Network Edges:", list(two_mode.edges()))
print("One-Mode Co-Authorship Edges:", list(one_mode.edges()))

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))

pos_2m = nx.bipartite_layout(two_mode, authors)
colors_2m = ['#90be6d' if n in authors else '#f9c74f' for n in two_mode.nodes()]
nx.draw(two_mode, pos_2m, ax=ax1, with_labels=True, node_color=colors_2m, node_size=1000, font_weight='bold')
ax1.set_title("Two-Mode Network (Authors & Papers)")

pos_1m = nx.circular_layout(one_mode)
nx.draw(one_mode, pos_1m, ax=ax2, with_labels=True, node_color='#90be6d', node_size=1000, font_weight='bold')
ax2.set_title("One-Mode Network (Co-Authors)")

plt.tight_layout()
plt.show()

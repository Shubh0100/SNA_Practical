import networkx as nx
from networkx.algorithms import bipartite
import matplotlib.pyplot as plt

affiliations = [
    ('Alice', 'Exam_Comm'), ('Alice', 'Sports_Comm'),
    ('Bob', 'Exam_Comm'),   ('Bob', 'Cultural_Comm'),
    ('Carol', 'Sports_Comm'), ('Carol', 'Tech_Comm'),
    ('Dave', 'Cultural_Comm'), ('Dave', 'Tech_Comm'),
    ('Eve', 'Exam_Comm')
]

persons = ['Alice', 'Bob', 'Carol', 'Dave', 'Eve']
committees = ['Exam_Comm', 'Sports_Comm', 'Cultural_Comm', 'Tech_Comm']

B = nx.Graph()
B.add_nodes_from(persons, bipartite=0)
B.add_nodes_from(committees, bipartite=1)
B.add_edges_from(affiliations)

P_net = bipartite.weighted_projected_graph(B, persons)
C_net = bipartite.weighted_projected_graph(B, committees)

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

pos_p = nx.spring_layout(P_net, seed=10)
weights_p = [P_net[u][v]['weight'] * 2 for u, v in P_net.edges()]
nx.draw(P_net, pos_p, ax=axes[0], with_labels=True, node_color='#8ecae6',
        node_size=1200, width=weights_p, font_weight='bold')
axes[0].set_title("Persons-by-Persons Sociogram")

pos_c = nx.spring_layout(C_net, seed=10)
weights_c = [C_net[u][v]['weight'] * 2 for u, v in C_net.edges()]
nx.draw(C_net, pos_c, ax=axes[1], with_labels=True, node_color='#ffb703',
        node_size=1400, width=weights_c, font_weight='bold')
axes[1].set_title("Committee-by-Committee Sociogram")

plt.tight_layout()
plt.show()

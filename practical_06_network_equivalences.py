import networkx as nx
import numpy as np
from itertools import combinations

G = nx.Graph()
G.add_edges_from([
    ('D', 'M1'), ('D', 'M2'),
    ('M1', 'W1'), ('M1', 'W2'),
    ('M2', 'W3'), ('M2', 'W4')
])

nodes = sorted(G.nodes())
adj = nx.to_numpy_array(G, nodelist=nodes, dtype=int)

# 1. Structural Equivalence
print("1. Structural Equivalence (Identical Neighbors):")
for i, j in combinations(range(len(nodes)), 2):
    u, v = nodes[i], nodes[j]
    row_u = np.delete(adj[i], [i, j])
    row_v = np.delete(adj[j], [i, j])
    if np.array_equal(row_u, row_v):
        print(f"   {u} and {v} are Structurally Equivalent (Neighbors: {list(G.neighbors(u))})")

# 2. Automorphic Equivalence
print("\n2. Automorphic Equivalence (Identical Structural Signatures):")
signatures = {}
for n in nodes:
    lengths = sorted(nx.single_source_shortest_path_length(G, n).values())
    sig = (G.degree(n), tuple(lengths))
    signatures.setdefault(sig, []).append(n)

for sig, group in signatures.items():
    if len(group) > 1:
        print(f"   Automorphic Class {group} -> (Degree, Distance Profile): {sig}")

# 3. Regular Equivalence
print("\n3. Regular Equivalence (Role Classes via Color Refinement):")
roles = {n: 1 for n in nodes}
for _ in range(3):
    new_roles = {}
    unique_sigs = {}
    for n in nodes:
        neighbor_role_set = tuple(sorted(set(roles[nbr] for nbr in G.neighbors(n))))
        if neighbor_role_set not in unique_sigs:
            unique_sigs[neighbor_role_set] = len(unique_sigs) + 1
        new_roles[n] = unique_sigs[neighbor_role_set]
    roles = new_roles

role_groups = {}
for n, r in roles.items():
    role_groups.setdefault(r, []).append(n)
for r_id, members in role_groups.items():
    print(f"   Role Class {r_id}: {members}")

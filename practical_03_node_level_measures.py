import networkx as nx

# Create a directed network to capture reciprocity as well
DG = nx.DiGraph()
DG.add_edges_from([
    ('A', 'B'), ('B', 'A'), ('A', 'C'), ('C', 'A'),
    ('B', 'C'), ('C', 'D'), ('D', 'E'), ('E', 'C'), ('B', 'E')
])

# (i) Density
density = nx.density(DG)

# (ii) Degree (Total, In-degree, Out-degree)
total_deg = dict(DG.degree())
in_deg = dict(DG.in_degree())
out_deg = dict(DG.out_degree())

# (iii) Reciprocity (ratio of mutual ties)
reciprocity = nx.overall_reciprocity(DG)

# (iv) Transitivity (Global clustering / triad closure)
transitivity = nx.transitivity(DG)

# (v) Freeman Degree Centralization (on underlying undirected structure)
UG = DG.to_undirected()
N = UG.number_of_nodes()
degs = list(dict(UG.degree()).values())
max_d = max(degs)
centralization = sum(max_d - d for d in degs) / ((N - 1) * (N - 2))

# (vi) Clustering Coefficient (Node-level and Average)
node_clustering = nx.clustering(UG)
avg_clustering = nx.average_clustering(UG)

print(f"(i) Density: {density:.4f}")
print(f"(ii) Total Degree: {total_deg}")
print(f"     In-Degree:    {in_deg}")
print(f"     Out-Degree:   {out_deg}")
print(f"(iii) Reciprocity: {reciprocity:.4f}")
print(f"(iv) Transitivity: {transitivity:.4f}")
print(f"(v) Degree Centralization: {centralization:.4f}")
print(f"(vi) Node Clustering: { {k: round(v, 3) for k, v in node_clustering.items()} }")
print(f"     Average Clustering: {avg_clustering:.4f}")

import pandas as pd
import numpy as np
import networkx as nx

# (i) Simulated Data Collection Form (2-Mode: Students x Clubs)
data_2mode = {
    'Coding': [1, 1, 0, 0],
    'Robotics': [1, 0, 1, 0],
    'Drama': [0, 1, 1, 1]
}
students = ['S1', 'S2', 'S3', 'S4']
df_2mode = pd.DataFrame(data_2mode, index=students)
print("--- Imported 2-Mode Dataset (Incidence Matrix) ---")
print(df_2mode)

# Convert 2-Mode DataFrame to Bipartite Graph
B = nx.Graph()
B.add_nodes_from(students, bipartite=0)
B.add_nodes_from(df_2mode.columns, bipartite=1)
for s in students:
    for c in df_2mode.columns:
        if df_2mode.loc[s, c] == 1:
            B.add_edge(s, c)
print(f"\n2-Mode Graph Nodes: {B.number_of_nodes()}, Edges: {B.number_of_edges()}")

# (ii) Matrix Transformations
M = df_2mode.values  # 4x3 Incidence Matrix

# 1. Transpose (Clubs x Students)
M_T = M.T
print("\n1. Transpose Matrix (Clubs x Students):\n", M_T)

# 2. One-Mode Projection via Matrix Multiplication (Students x Students)
S_by_S = np.dot(M, M_T)
print("\n2. Student-by-Student Co-membership Matrix (M * M^T):\n", S_by_S)

# 3. Dichotomization (Convert weighted matrix to binary at threshold >= 1, zeroing diagonal)
binary_S = (S_by_S >= 1).astype(int)
np.fill_diagonal(binary_S, 0)
print("\n3. Dichotomized Binary Adjacency Matrix (Threshold >= 1):\n", binary_S)

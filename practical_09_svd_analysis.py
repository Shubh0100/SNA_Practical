import numpy as np
import networkx as nx
import matplotlib.pyplot as plt

G = nx.barbell_graph(4, 1)
nodes = list(G.nodes())
A = nx.to_numpy_array(G, nodelist=nodes)

# Perform SVD: A = U * Sigma * Vt
U, S, Vt = np.linalg.svd(A, full_matrices=False)

explained_variance = (S ** 2) / np.sum(S ** 2)

print("Singular Values (Sigma):", np.round(S, 3))
print("Explained Variance Ratio:", np.round(explained_variance, 3))

k = 2
A_rank2 = U[:, :k] @ np.diag(S[:k]) @ Vt[:k, :]
print("\nRank-2 Reconstructed Matrix (rounded):\n", np.round(A_rank2, 2))

plt.figure(figsize=(6, 5))
plt.scatter(U[:, 0], U[:, 1], s=200, c='#4361ee')
for i, txt in enumerate(nodes):
    plt.annotate(f"Node {txt}", (U[i, 0] + 0.01, U[i, 1] + 0.01), fontweight='bold')

plt.axhline(0, color='gray', linestyle='--', linewidth=0.8)
plt.axvline(0, color='gray', linestyle='--', linewidth=0.8)
plt.title("2D SVD Latent Space Embedding of Network")
plt.xlabel("Singular Vector 1 (U1)")
plt.ylabel("Singular Vector 2 (U2)")
plt.show()

import numpy as np
import pandas as pd

actors = ['A1', 'A2', 'A3', 'A4', 'A5', 'A6']
events = ['E1', 'E2', 'E3', 'E4', 'E5']

M = np.array([
    [1, 1, 1, 1, 0],  # A1 (Core)
    [1, 1, 1, 0, 1],  # A2 (Core)
    [1, 1, 1, 0, 0],  # A3 (Core)
    [1, 0, 0, 0, 0],  # A4 (Periphery)
    [0, 1, 0, 0, 0],  # A5 (Periphery)
    [0, 0, 0, 1, 0],  # A6 (Periphery)
])

U, S, Vt = np.linalg.svd(M, full_matrices=False)
actor_coreness = np.abs(U[:, 0])
event_coreness = np.abs(Vt[0, :])

actor_coreness /= actor_coreness.max()
event_coreness /= event_coreness.max()

actor_class = {actors[i]: ('Core' if actor_coreness[i] >= 0.5 else 'Periphery') for i in range(len(actors))}
event_class = {events[j]: ('Core' if event_coreness[j] >= 0.5 else 'Periphery') for j in range(len(events))}

print("--- Actor Coreness & Classification ---")
for a in actors:
    idx = actors.index(a)
    print(f"  {a}: Score = {actor_coreness[idx]:.3f} -> {actor_class[a]}")

print("\n--- Event Coreness & Classification ---")
for e in events:
    idx = events.index(e)
    print(f"  {e}: Score = {event_coreness[idx]:.3f} -> {event_class[e]}")

print("\n--- Identified Ties by Core-Periphery Block ---")
ties = []
for i, a in enumerate(actors):
    for j, e in enumerate(events):
        if M[i, j] == 1:
            tie_type = f"{actor_class[a]}-{event_class[e]}"
            ties.append((a, e, tie_type))

df_ties = pd.DataFrame(ties, columns=['Actor', 'Event', 'Tie_Category'])
print(df_ties.to_string(index=False))

a_order = np.argsort(-actor_coreness)
e_order = np.argsort(-event_coreness)
M_sorted = pd.DataFrame(
    M[np.ix_(a_order, e_order)],
    index=[actors[i] for i in a_order],
    columns=[events[j] for j in e_order]
)
print("\n--- Permuted Core-Periphery Block Matrix ---")
print(M_sorted)

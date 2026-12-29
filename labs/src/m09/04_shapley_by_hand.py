# title: 4. Shapley values by hand: average marginal contributions
from itertools import permutations

# Score when only the features in the set are known (a toy model with an interaction).
V = {frozenset(): 0.10, frozenset({"anemia"}): 0.18, frozenset({"HF"}): 0.20, frozenset({"anemia", "HF"}): 0.34}
players = ["anemia", "HF"]

phi = {p: 0.0 for p in players}
orders = list(permutations(players))
for order in orders:
    known = frozenset()
    for p in order:
        gain = V[known | {p}] - V[known]
        print(f"order {order}: adding {p:6s} gains {gain:.2f}")
        phi[p] += gain / len(orders)
        known = known | {p}
print("\nShapley values:", {k: round(v, 3) for k, v in phi.items()})
print("baseline + sum =", round(V[frozenset()] + sum(phi.values()), 3), "= score with both features", V[frozenset(players)])

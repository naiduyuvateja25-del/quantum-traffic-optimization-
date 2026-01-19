import itertools
import pickle
import random

Q = {}

lambda_penalty = 50  # Must be > max route cost (22)

# Example: Add route costs (travel times in minutes)
route_costs = {
    (0, 0): 15,  # vehicle 0, route 0: 15 minutes
    (0, 1): 20,  # vehicle 0, route 1: 20 minutes
    (0, 2): 12,  # vehicle 0, route 2: 12 minutes
    (1, 0): 18,  # vehicle 1, route 0: 18 minutes
    (1, 1): 14,  # vehicle 1, route 1: 14 minutes
    (1, 2): 22,  # vehicle 1, route 2: 22 minutes
    (2, 0): 16,  # vehicle 2, route 0: 16 minutes
    (2, 1): 19,  # vehicle 2, route 1: 19 minutes
    (2, 2): 13,  # vehicle 2, route 2: 13 minutes
}

vehicles = {
    0: [0,1,2],
    1: [0,1,2],
    2: [0,1,2]
}

# Objective: Minimize total travel time
for v, routes in vehicles.items():
    for r in routes:
        cost = route_costs[(v, r)]
        Q[(f"x_{v}_{r}", f"x_{v}_{r}")] = cost  # Cost for selecting this route

# Constraint: each vehicle picks exactly one route
for v, routes in vehicles.items():
    for r in routes:
        Q[(f"x_{v}_{r}", f"x_{v}_{r}")] -= lambda_penalty  # Add penalty to diagonal

    for r1, r2 in itertools.combinations(routes, 2):
        Q[(f"x_{v}_{r1}", f"x_{v}_{r2}")] = lambda_penalty  # Penalty for selecting multiple

# Save QUBO to file
with open("qubo.pkl", "wb") as f:
    pickle.dump(Q, f)

print("QUBO created and saved with route optimization")

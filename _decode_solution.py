import pickle

# Route costs (travel times in minutes)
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

# Load the solution from the response
# This should be updated with actual solver output
sample = {
    'x_0_0': 0,
    'x_0_1': 0,
    'x_0_2': 1,
    'x_1_0': 0,
    'x_1_1': 1,
    'x_1_2': 0,
    'x_2_0': 0,
    'x_2_1': 0,
    'x_2_2': 1
}

print("Decoded solution:")
total_time = 0
for var, val in sample.items():
    if val == 1:
        v, r = map(int, var.split('_')[1:])
        cost = route_costs[(v, r)]
        total_time += cost
        print(f"Vehicle {v} selects route {r} (cost: {cost} minutes)")

print(f"\nTotal travel time: {total_time} minutes")
print(f"Average time per vehicle: {total_time/3:.1f} minutes")

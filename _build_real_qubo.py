import networkx as nx
import osmnx as ox
import pickle
import itertools

# Load the road network and routes
G = ox.load_graphml("road_network.graphml")
G_simple = nx.Graph(G)  # Convert to simple graph

with open("routes.pkl", "rb") as f:
    routes = pickle.load(f)

# Calculate actual travel times for each route
route_costs = {}
vehicles = {}

for vehicle_id, vehicle_routes in routes.items():
    vehicles[vehicle_id] = []
    for route_id, path in enumerate(vehicle_routes):
        # Calculate total travel time for this path
        travel_time = 0
        for i in range(len(path) - 1):
            try:
                edge_data = G_simple.get_edge_data(path[i], path[i+1])
                if edge_data and 'travel_time' in edge_data:
                    travel_time += edge_data['travel_time']
                else:
                    # Fallback: estimate based on distance and speed
                    # This is approximate since we don't have exact edge data
                    travel_time += 1  # 1 minute fallback
            except:
                travel_time += 1  # 1 minute fallback

        route_costs[(vehicle_id, route_id)] = max(1, int(travel_time))  # Ensure positive cost
        vehicles[vehicle_id].append(route_id)

print("Calculated route costs:")
for (v, r), cost in route_costs.items():
    print(f"Vehicle {v}, Route {r}: {cost} minutes")

# Build QUBO with real route costs
Q = {}
max_cost = max(route_costs.values())
lambda_penalty = max_cost + 1  # Penalty > max route cost to ensure constraint satisfaction

print(f"Max route cost: {max_cost} minutes")
print(f"Using penalty: {lambda_penalty}")
for v, routes_list in vehicles.items():
    for r in routes_list:
        cost = route_costs[(v, r)]
        Q[(f"x_{v}_{r}", f"x_{v}_{r}")] = cost

# Constraint: each vehicle picks exactly one route
for v, routes_list in vehicles.items():
    for r in routes_list:
        Q[(f"x_{v}_{r}", f"x_{v}_{r}")] -= lambda_penalty  # Add penalty to diagonal

    for r1, r2 in itertools.combinations(routes_list, 2):
        Q[(f"x_{v}_{r1}", f"x_{v}_{r2}")] = lambda_penalty  # Penalty for selecting multiple

# Save QUBO to file
with open("qubo_real.pkl", "wb") as f:
    pickle.dump(Q, f)

# Save route costs for decoding
with open("route_costs.pkl", "wb") as f:
    pickle.dump(route_costs, f)

print(f"\nQUBO created with {len(vehicles)} vehicles and real Bangalore road data!")
print("Saved to qubo_real.pkl and route_costs.pkl")
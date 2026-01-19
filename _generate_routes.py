import networkx as nx
import osmnx as ox
from itertools import islice
import pickle

G = ox.load_graphml("road_network.graphml")

# Convert to simple graph (remove parallel edges)
G_simple = nx.Graph(G)

origins = list(G_simple.nodes)[:5]
destinations = list(G_simple.nodes)[10:15]

routes = {}

for i, (o, d) in enumerate(zip(origins, destinations)):
    try:
        # Get up to 3 shortest paths
        k_paths = list(islice(nx.shortest_simple_paths(G_simple, o, d, weight='travel_time'), 3))
        routes[i] = k_paths
        print(f"Vehicle {i}: Generated {len(k_paths)} routes from {o} to {d}")
    except nx.NetworkXNoPath:
        print(f"Vehicle {i}: No path found from {o} to {d}")
        routes[i] = []

# Save routes to file
with open("routes.pkl", "wb") as f:
    pickle.dump(routes, f)

print("Generated routes for vehicles and saved to routes.pkl")

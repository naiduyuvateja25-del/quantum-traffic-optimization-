import osmnx as ox
import networkx as nx

place = "Indiranagar, Bangalore, India"

G = ox.graph_from_place(place, network_type="drive")

# Add fallback speeds for different road types (in km/h)
hwy_speeds = {
    'motorway': 80,
    'trunk': 60,
    'primary': 50,
    'secondary': 40,
    'tertiary': 30,
    'residential': 25,
    'unclassified': 25
}

G = ox.add_edge_speeds(G, hwy_speeds=hwy_speeds, fallback=25)
G = ox.add_edge_travel_times(G)

ox.save_graphml(G, "road_network.graphml")
print("Road network saved")

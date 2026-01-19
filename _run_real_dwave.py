from dwave.samplers import SimulatedAnnealingSampler
import dimod
import pickle

# Load the real QUBO from Bangalore road data
with open("qubo_real.pkl", "rb") as f:
    Q = pickle.load(f)

print(f"Solving QUBO with {len(Q)} terms for 5 vehicles in Bangalore...")

sampler = SimulatedAnnealingSampler()

response = sampler.sample_qubo(Q, num_reads=100)

print("Optimal solution found:")
print(response.first)
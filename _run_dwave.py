from dwave.samplers import SimulatedAnnealingSampler
import dimod
import pickle

# Load QUBO from file
with open("qubo.pkl", "rb") as f:
    Q = pickle.load(f)

sampler = SimulatedAnnealingSampler()

response = sampler.sample_qubo(Q, num_reads=100)

print(response.first)

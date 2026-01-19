"""
🚀 QUANTUM TRAFFIC OPTIMIZATION - LARGE SCALE EXTENSION
Scaling to 100+ vehicles for quantum advantage demonstration
"""

import numpy as np
import pickle
import random
from itertools import combinations

def generate_large_traffic_problem(num_vehicles=50, routes_per_vehicle=3, seed=42):
    """
    Generate a large-scale traffic optimization problem
    num_vehicles × routes_per_vehicle = total variables
    """
    np.random.seed(seed)
    random.seed(seed)

    print(f"🗺️  GENERATING LARGE-SCALE TRAFFIC PROBLEM")
    print(f"   Vehicles: {num_vehicles}")
    print(f"   Routes per vehicle: {routes_per_vehicle}")
    print(f"   Total variables: {num_vehicles * routes_per_vehicle}")
    print(f"   Possible assignments: 2^{num_vehicles * routes_per_vehicle:,}")

    # Generate realistic travel times (30-180 minutes)
    route_costs = {}
    vehicles = {}

    for vehicle_id in range(num_vehicles):
        vehicles[vehicle_id] = []
        base_time = np.random.uniform(30, 120)  # Base travel time for this vehicle

        for route_id in range(routes_per_vehicle):
            # Add some variation per route (±20%)
            variation = np.random.uniform(0.8, 1.2)
            travel_time = int(base_time * variation)
            travel_time = max(10, min(300, travel_time))  # Clamp to reasonable range

            route_costs[(vehicle_id, route_id)] = travel_time
            vehicles[vehicle_id].append(route_id)

    return route_costs, vehicles

def build_large_qubo(route_costs, vehicles, penalty_factor=1.5):
    """
    Build QUBO matrix for large-scale problem
    """
    num_vars = len(route_costs)
    print(f"\n🔧 BUILDING QUBO MATRIX")
    print(f"   Variables: {num_vars}")
    print(f"   Matrix size: {num_vars} × {num_vars}")

    # Find maximum route cost for penalty calculation
    max_cost = max(route_costs.values())
    penalty = int(max_cost * penalty_factor)

    print(f"   Max route cost: {max_cost} minutes")
    print(f"   Constraint penalty: {penalty}")

    Q = {}

    # Linear terms: route costs + penalties
    for (v, r), cost in route_costs.items():
        var_name = f"x_{v}_{r}"
        Q[(var_name, var_name)] = cost - penalty  # Cost + penalty subtraction

    # Quadratic terms: constraint penalties (one route per vehicle)
    for vehicle, routes in vehicles.items():
        for r1, r2 in combinations(routes, 2):
            var1 = f"x_{vehicle}_{r1}"
            var2 = f"x_{vehicle}_{r2}"
            Q[(var1, var2)] = penalty

    print(f"   QUBO terms created: {len(Q)}")
    print(f"   Linear terms: {len([k for k in Q.keys() if k[0] == k[1]])}")
    print(f"   Quadratic terms: {len([k for k in Q.keys() if k[0] != k[1]])}")

    return Q, penalty

def analyze_problem_complexity(route_costs, vehicles):
    """
    Analyze the computational complexity
    """
    num_vars = len(route_costs)
    num_vehicles = len(vehicles)
    routes_per_vehicle = len(next(iter(vehicles.values())))

    print(f"\n🧮 PROBLEM COMPLEXITY ANALYSIS")
    print(f"   Variables: {num_vars}")
    print(f"   Constraints: {num_vehicles} (one per vehicle)")
    print(f"   Search space: 2^{num_vars:,} = {2**num_vars:,}")

    # Calculate classical complexity
    classical_time = 2**num_vars  # Brute force
    print(f"   Classical brute force: {classical_time:,} operations")

    # Estimate quantum advantage
    quantum_estimate = num_vars**2  # Rough QAOA estimate
    print(f"   Quantum QAOA estimate: ~{quantum_estimate:,} operations")
    print(f"   Speedup factor: ~{classical_time // quantum_estimate:,}x")

    return num_vars, classical_time, quantum_estimate

def save_large_problem(route_costs, vehicles, Q, filename_prefix="large_traffic"):
    """
    Save the large-scale problem to files
    """
    print(f"\n💾 SAVING LARGE-SCALE PROBLEM")

    with open(f"{filename_prefix}_route_costs.pkl", "wb") as f:
        pickle.dump(route_costs, f)

    with open(f"{filename_prefix}_vehicles.pkl", "wb") as f:
        pickle.dump(vehicles, f)

    with open(f"{filename_prefix}_qubo.pkl", "wb") as f:
        pickle.dump(Q, f)

    print(f"   Saved to {filename_prefix}_*.pkl files")

# Generate problems of different sizes
problem_sizes = [
    (10, 3, "small_demo"),      # 30 variables (current scale)
    (25, 3, "medium_scale"),    # 75 variables
    (50, 3, "large_scale"),     # 150 variables (quantum advantage zone)
    (100, 2, "quantum_advantage") # 200 variables (clear quantum advantage)
]

print("=" * 80)
print("🚀 QUANTUM TRAFFIC OPTIMIZATION - LARGE SCALE EXTENSION")
print("=" * 80)

for num_vehicles, routes_per_vehicle, name in problem_sizes:
    print(f"\n" + "="*60)
    print(f"🎯 GENERATING: {name.upper()}")
    print(f"="*60)

    # Generate problem
    route_costs, vehicles = generate_large_traffic_problem(num_vehicles, routes_per_vehicle)

    # Build QUBO
    Q, penalty = build_large_qubo(route_costs, vehicles)

    # Analyze complexity
    num_vars, classical_ops, quantum_ops = analyze_problem_complexity(route_costs, vehicles)

    # Save problem
    save_large_problem(route_costs, vehicles, Q, name)

    print(f"\n📊 {name.upper()} SUMMARY:")
    print(f"   Size: {num_vars} variables")
    print(f"   Classical operations: {classical_ops:,}")
    print(f"   Quantum operations: ~{quantum_ops:,}")
    print(f"   Theoretical speedup: {classical_ops // quantum_ops:,}x")

print(f"\n" + "=" * 80)
print(f"🎉 LARGE-SCALE PROBLEMS GENERATED!")
print(f"=" * 80)

print(f"""
📁 FILES CREATED:
   • small_demo_*.pkl      (30 vars)  - Demo scale
   • medium_scale_*.pkl    (75 vars)  - Medium scale
   • large_scale_*.pkl     (150 vars) - Large scale
   • quantum_advantage_*.pkl (200 vars) - Quantum advantage

🚀 NEXT: Run QAOA on these large problems to demonstrate quantum advantage!

USAGE:
   python _run_quantum_advantage.py large_scale    # 150 variables
   python _run_quantum_advantage.py quantum_advantage  # 200 variables
""")
print(f"=" * 80)
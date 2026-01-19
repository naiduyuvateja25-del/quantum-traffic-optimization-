#!/usr/bin/env python3
"""
Quantum Traffic Optimization Main Script

This script runs the complete quantum traffic optimization pipeline:
1. Build QUBO with route optimization
2. Solve using quantum simulation
3. Decode and display results
"""

import subprocess
import sys
import os

def run_command(cmd, description):
    """Run a command and print description"""
    print(f"\n=== {description} ===")
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, cwd=os.getcwd())
        print(result.stdout)
        if result.stderr:
            print("Errors:", result.stderr)
        return result.returncode == 0
    except Exception as e:
        print(f"Error running command: {e}")
        return False

def main():
    print("🚗 Quantum Traffic Optimization Pipeline")
    print("=" * 50)

    # Step 1: Build QUBO
    if not run_command("qenv\\Scripts\\activate && python _build_qubo.py", "Building QUBO with route optimization"):
        sys.exit(1)

    # Step 2: Solve with quantum simulator
    if not run_command("qenv\\Scripts\\activate && python _run_dwave.py", "Solving with quantum simulated annealing"):
        sys.exit(1)

    # Step 3: Decode solution
    if not run_command("qenv\\Scripts\\activate && python _decode_solution.py", "Decoding optimal route assignments"):
        sys.exit(1)

    print("\n✅ Pipeline completed successfully!")
    print("\n💡 To extend this project:")
    print("   - Add real traffic data from maps")
    print("   - Include time windows and capacity constraints")
    print("   - Add visualization with matplotlib")
    print("   - Compare quantum vs classical performance")

if __name__ == "__main__":
    main()
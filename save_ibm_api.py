"""
IBM Quantum Setup - Save Your API Key
"""

from qiskit_ibm_runtime import QiskitRuntimeService

print("=" * 70)
print("🔑 IBM QUANTUM API KEY SETUP")
print("=" * 70)

# Your API token
api_token = "4arXhzOjmm9g65m3ow2WBqlRIlQNzMnXXvU2Sg-P-AXv"

try:
    print("\n⏳ Saving your API key...")
    print(f"   Token: {api_token[:10]}...{api_token[-10:]}")

    # Save the account
    QiskitRuntimeService.save_account(
        channel="ibm_quantum_platform",
        token=api_token
    )

    print("\n✅ API key saved successfully!")

    # Verify it worked
    print("\n🔍 Verifying connection...")
    service = QiskitRuntimeService()

    # Get available backends
    backends = service.backends()
    print(f"\n✅ Connected! Available quantum backends:")

    for i, backend in enumerate(backends[:8], 1):
        status = "🟢" if backend.status().operational else "🔴"
        print(f"   {i}. {status} {backend.name} ({backend.num_qubits} qubits)")

    print(f"\n   ... and {len(backends) - 8} more!" if len(backends) > 8 else "")

    print("\n" + "=" * 70)
    print("🚀 YOU'RE READY TO USE IBM QUANTUM!")
    print("=" * 70)
    print("\nYour token is saved in: ~/.qiskit/qiskit-ibm.json")
    print("You can now run your optimization on REAL quantum computers!")
    print("\nNext: Run python _run_on_ibm_quantum.py")
    print("=" * 70)

except Exception as e:
    print(f"\n❌ Error saving API key: {e}")
    print("\nTroubleshooting:")
    print("1. Check your token is correct")
    print("2. Verify internet connection")
    print("3. Try again")
    exit(1)
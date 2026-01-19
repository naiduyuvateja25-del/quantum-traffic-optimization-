"""
IBM Quantum Setup - Save Your API Key
Run this ONCE to save your API key locally
"""

from qiskit_ibm_runtime import QiskitRuntimeService

print("=" * 70)
print("🔑 IBM QUANTUM API KEY SETUP")
print("=" * 70)

# Get your API token
api_token = input("\n📝 Enter your IBM Quantum API token: ").strip()

if not api_token:
    print("\n❌ No token provided!")
    exit(1)

try:
    print("\n⏳ Saving your API key...")
    
    # Save the account
    QiskitRuntimeService.save_account(
        channel="ibm_quantum",
        token=api_token
    )
    
    print("\n✅ API key saved successfully!")
    print("\nYour IBM Quantum account is now configured!")
    
    # Verify it worked
    print("\n🔍 Verifying connection...")
    service = QiskitRuntimeService()
    
    # Get available backends
    backends = service.backends()
    print(f"\n✅ Connected! Available quantum backends:")
    
    for i, backend in enumerate(backends[:5], 1):
        print(f"   {i}. {backend.name} ({backend.num_qubits} qubits)")
    
    print(f"\n   ... and {len(backends) - 5} more!" if len(backends) > 5 else "")
    
    print("\n" + "=" * 70)
    print("✅ YOU'RE READY TO USE IBM QUANTUM!")
    print("=" * 70)
    print("\nYour token is saved in: ~/.qiskit/qiskit-ibm.json")
    print("You can now run your optimization on REAL quantum computers!")
    print("\nRun: python _run_on_ibm_quantum.py")
    print("=" * 70)
    
except Exception as e:
    print(f"\n❌ Error saving API key: {e}")
    print("\nTroubleshooting:")
    print("1. Check your token is correct")
    print("2. Verify internet connection")
    print("3. Try again")
    exit(1)
